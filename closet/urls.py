from django.urls import path

from . import views


urlpatterns = [

    # ======================================================
    # AUTHENTICATION
    # ======================================================

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'login/',
        views.user_login,
        name='login'
    ),

    path(
        'logout/',
        views.user_logout,
        name='logout'
    ),

    # ======================================================
    # DASHBOARD
    # ======================================================

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # ======================================================
    # CLOSET
    # ======================================================

    path(
        'closet/',
        views.closet,
        name='closet'
    ),

    path(
        'closet/add/',
        views.add_clothing,
        name='add_clothing'
    ),

    path(
        'closet/edit/<int:id>/',
        views.edit_clothing,
        name='edit_clothing'
    ),

    path(
        'closet/delete/<int:id>/',
        views.delete_clothing,
        name='delete_clothing'
    ),

    # ======================================================
    # FAVORITES
    # ======================================================

    path(
        'closet/favorite/<int:id>/',
        views.toggle_favorite,
        name='toggle_favorite'
    ),

    # ======================================================
    # OUTFITS
    # ======================================================

    path(
        'outfits/',
        views.outfits,
        name='outfits'
    ),

    path(
        'outfits/add/',
        views.add_outfit,
        name='add_outfit'
    ),

    path(
        'outfits/edit/<int:id>/',
        views.edit_outfit,
        name='edit_outfit'
    ),

    path(
        'outfits/delete/<int:id>/',
        views.delete_outfit,
        name='delete_outfit'
    ),

    path(
        'outfits/wear/<int:id>/',
        views.wear_outfit,
        name='wear_outfit'
    ),

    # ======================================================
    # OUTFIT SUGGESTIONS
    # ======================================================

    path(
        'suggestions/',
        views.outfit_suggestions,
        name='outfit_suggestions'
    ),

    path(
        'suggestions/save/',
        views.save_generated_outfit,
        name='save_generated_outfit'
    ),
]