from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def saved_items(request):
    # Fetch products the user has liked/saved using the related_name 'saved_products'
    # we defined in the Product model.
    items = request.user.saved_products.all()
    return render(request, 'saved/index.html', {'items': items})

