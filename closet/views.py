from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserCreationForm
)
from django.db.models import Sum
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render
)
from django.views.decorators.http import require_POST

from .models import ClothingItem, Outfit
from .forms import ClothingItemForm, OutfitForm


# ==========================================================
# AUTHENTICATION
# ==========================================================

def register(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Your CLOSET. account has been created.'
            )

            return redirect('dashboard')

    else:

        form = UserCreationForm()

    return render(
        request,
        'closet/register.html',
        {'form': form}
    )


def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('dashboard')

    else:

        form = AuthenticationForm()

    return render(
        request,
        'closet/login.html',
        {'form': form}
    )


@login_required
def user_logout(request):

    logout(request)

    return redirect('login')


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def colors_match(item1, item2):

    if not item1.color or not item2.color:
        return True

    return (
        item1.color.strip().lower()
        == item2.color.strip().lower()
    )


def occasion_match(item1, item2):

    if not item1.occasion or not item2.occasion:
        return True

    return (
        item1.occasion.strip().lower()
        == item2.occasion.strip().lower()
    )


def season_match(item1, item2):

    if not item1.season or not item2.season:
        return True

    return (
        item1.season == item2.season
        or item1.season == 'All Season'
        or item2.season == 'All Season'
    )


# ==========================================================
# DASHBOARD
# ==========================================================

@login_required
def dashboard(request):

    clothes = ClothingItem.objects.filter(
        user=request.user
    )

    outfits = Outfit.objects.filter(
        user=request.user
    )

    total_items = clothes.count()

    total_outfits = outfits.count()

    favorite_count = clothes.filter(
        is_favorite=True
    ).count()

    total_categories = (
        clothes.values('category')
        .distinct()
        .count()
    )

    total_favorites = favorite_count

    most_worn_item = (
        clothes.order_by('-times_worn')
        .first()
    )

    most_worn_count = (
        most_worn_item.times_worn
        if most_worn_item
        else 0
    )

    recent_clothes = (
        clothes.order_by('-created_at')[:6]
    )

    total_value = (
        clothes.aggregate(
            total=Sum('price')
        )['total']
        or Decimal('0')
    )

    worn_items = clothes.filter(
        times_worn__gt=0
    ).count()

    unworn_items = clothes.filter(
        times_worn=0
    ).count()

    current_outfit = (
        outfits
        .prefetch_related('items')
        .order_by('-created_at')
        .first()
    )

    context = {
        'total_items': total_items,
        'total_outfits': total_outfits,
        'favorite_count': favorite_count,
        'total_favorites': total_favorites,
        'total_categories': total_categories,
        'most_worn_item': most_worn_item,
        'most_worn_count': most_worn_count,
        'recent_clothes': recent_clothes,
        'total_value': total_value,
        'worn_items': worn_items,
        'unworn_items': unworn_items,
        'current_outfit': current_outfit,
    }

    return render(
        request,
        'closet/dashboard.html',
        context
    )


# ==========================================================
# CLOSET
# ==========================================================

@login_required
def closet(request):

    clothes = ClothingItem.objects.filter(
        user=request.user
    ).order_by('-created_at')

    category = request.GET.get('category')

    if category:
        clothes = clothes.filter(
            category=category
        )

    context = {
        'clothes': clothes,
        'selected_category': category,
        'categories': ClothingItem.CATEGORY_CHOICES,
    }

    return render(
        request,
        'closet/closet.html',
        context
    )


@login_required
def add_clothing(request):

    if request.method == 'POST':

        form = ClothingItemForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            clothing = form.save(
                commit=False
            )

            clothing.user = request.user

            clothing.save()

            messages.success(
                request,
                'Piece added to your wardrobe.'
            )

            return redirect('closet')

    else:

        form = ClothingItemForm()

    return render(
        request,
        'closet/add_clothing.html',
        {'form': form}
    )


@login_required
def edit_clothing(request, id):

    clothing = get_object_or_404(
        ClothingItem,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ClothingItemForm(
            request.POST,
            request.FILES,
            instance=clothing
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Wardrobe piece updated.'
            )

            return redirect('closet')

    else:

        form = ClothingItemForm(
            instance=clothing
        )

    return render(
        request,
        'closet/edit_clothing.html',
        {
            'form': form,
            'clothing': clothing
        }
    )


@login_required
def delete_clothing(request, id):

    clothing = get_object_or_404(
        ClothingItem,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        clothing.delete()

        messages.success(
            request,
            'Piece removed from your wardrobe.'
        )

        return redirect('closet')

    return render(
        request,
        'closet/delete_clothing.html',
        {'clothing': clothing}
    )


# ==========================================================
# FAVORITES
# ==========================================================

@login_required
@require_POST
def toggle_favorite(request, id):

    clothing = get_object_or_404(
        ClothingItem,
        id=id,
        user=request.user
    )

    clothing.is_favorite = not clothing.is_favorite

    clothing.save(
        update_fields=['is_favorite']
    )

    return redirect(
        request.META.get(
            'HTTP_REFERER',
            'closet'
        )
    )


# ==========================================================
# OUTFITS
# ==========================================================

@login_required
def outfits(request):

    outfit_list = (
        Outfit.objects
        .filter(user=request.user)
        .prefetch_related('items')
        .order_by('-created_at')
    )

    return render(
        request,
        'closet/outfits.html',
        {
            'outfits': outfit_list
        }
    )


@login_required
def add_outfit(request):

    if request.method == 'POST':

        form = OutfitForm(
            request.POST,
            request.FILES,
            user=request.user
        )

        if form.is_valid():

            outfit = form.save(
                commit=False
            )

            outfit.user = request.user

            outfit.save()

            form.save_m2m()

            messages.success(
                request,
                'Outfit created successfully.'
            )

            return redirect('outfits')

    else:

        form = OutfitForm(
            user=request.user
        )

    return render(
        request,
        'closet/add_outfit.html',
        {
            'form': form
        }
    )


@login_required
def edit_outfit(request, id):

    outfit = get_object_or_404(
        Outfit,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = OutfitForm(
            request.POST,
            request.FILES,
            instance=outfit,
            user=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Outfit updated successfully.'
            )

            return redirect('outfits')

    else:

        form = OutfitForm(
            instance=outfit,
            user=request.user
        )

    return render(
        request,
        'closet/edit_outfit.html',
        {
            'form': form,
            'outfit': outfit
        }
    )


@login_required
def delete_outfit(request, id):

    outfit = get_object_or_404(
        Outfit,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        outfit.delete()

        messages.success(
            request,
            'Outfit deleted.'
        )

        return redirect('outfits')

    return render(
        request,
        'closet/delete_outfit.html',
        {'outfit': outfit}
    )


@login_required
@require_POST
def wear_outfit(request, id):

    outfit = get_object_or_404(
        Outfit,
        id=id,
        user=request.user
    )

    items = outfit.items.filter(
        user=request.user
    )

    for item in items:

        item.times_worn += 1

        item.save(
            update_fields=['times_worn']
        )

    messages.success(
        request,
        f'"{outfit.name}" marked as worn.'
    )

    return redirect('outfits')


# ==========================================================
# OUTFIT SUGGESTIONS
# ==========================================================

@login_required
def outfit_suggestions(request):

    clothes = ClothingItem.objects.filter(
        user=request.user
    )

    dresses = clothes.filter(
        category='Dresses'
    )

    tops = clothes.filter(
        category='Tops'
    )

    bottoms = clothes.filter(
        category='Bottoms'
    )

    suggestions = []

    # Dress suggestions
    for dress in dresses[:6]:

        suggestions.append({
            'name': dress.name,
            'items': [dress],
            'type': 'Dress Look',
            'occasion': dress.occasion
        })

    # Top + bottom suggestions
    for top in tops[:6]:

        for bottom in bottoms[:6]:

            if (
                colors_match(top, bottom)
                or occasion_match(top, bottom)
                or season_match(top, bottom)
            ):

                suggestions.append({
                    'name': f'{top.name} + {bottom.name}',
                    'items': [top, bottom],
                    'type': 'Mix & Match',
                    'occasion': (
                        top.occasion
                        or bottom.occasion
                    )
                })

                break

    return render(
        request,
        'closet/suggestions.html',
        {
            'suggestions': suggestions
        }
    )


@login_required
@require_POST
def save_generated_outfit(request):

    name = request.POST.get(
        'name',
        'Generated Outfit'
    )

    item_ids = request.POST.getlist(
        'items'
    )

    items = ClothingItem.objects.filter(
        id__in=item_ids,
        user=request.user
    )

    if not items.exists():

        messages.error(
            request,
            'No valid wardrobe pieces selected.'
        )

        return redirect(
            'outfit_suggestions'
        )

    outfit = Outfit.objects.create(
        user=request.user,
        name=name
    )

    outfit.items.set(items)

    messages.success(
        request,
        'Outfit saved to your collection.'
    )

    return redirect('outfits')