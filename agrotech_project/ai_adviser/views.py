from django.shortcuts import render
from django.http import JsonResponse

def advise(request):
    if request.method == 'POST':
        # Get data from the form
        try:
            ph = float(request.POST.get('ph', 6.5))
            moisture = float(request.POST.get('moisture', 40))
            soil_type = request.POST.get('soil_type', 'Loamy')
            crop = request.POST.get('crop', 'Potato')
            
            # Logic-based AI Advice
            if ph < 5.5:
                advice = f"Your soil is too acidic for {crop}. Recommendation: Apply agricultural lime to raise pH."
            elif ph > 7.5:
                advice = f"Your soil is too alkaline. Recommendation: Apply sulfur or organic mulch to lower pH."
            elif moisture < 30:
                advice = f"Low moisture detected! Recommendation: Increase irrigation immediately for your {crop}."
            elif moisture > 80:
                advice = f"Soil is waterlogged. Recommendation: Improve drainage to prevent root rot in your {crop}."
            else:
                advice = f"Conditions are optimal for {crop} in {soil_type} soil. Maintain current schedule."

            return JsonResponse({'advice': advice})
        except ValueError:
            return JsonResponse({'error': 'Invalid input values'}, status=400)

    # Render the initial page
    return render(request, 'ai_adviser/index.html')