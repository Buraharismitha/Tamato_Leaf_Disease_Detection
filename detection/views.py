
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Avg

from .models import DetectionRecord
from .forms import DetectionForm
from .predictor import predict_disease


def home(request):
    return render(request, 'detection/home.html')


def dashboard(request):
    total_images = DetectionRecord.objects.count()

    healthy_images = DetectionRecord.objects.filter(
        disease_name__icontains='healthy'
    ).count()

    diseased_images = DetectionRecord.objects.exclude(
        disease_name__icontains='healthy'
    ).exclude(
        disease_name=''
    ).exclude(
        disease_name__isnull=True
    ).count()

    average_confidence = DetectionRecord.objects.filter(
        status='Completed'
    ).aggregate(
        average=Avg('confidence')
    )['average']

    recent_records = DetectionRecord.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_images': total_images,
        'healthy_images': healthy_images,
        'diseased_images': diseased_images,
        'average_confidence': average_confidence,
        'recent_records': recent_records,
    }

    return render(request, 'detection/dashboard.html', context)


    

def detection_page(request):

    if request.method == 'POST':

        form = DetectionForm(request.POST, request.FILES)

        if form.is_valid():

            record = form.save()

            try:
                prediction = predict_disease(record.image.path)

                record.disease_name = prediction['disease']
                record.confidence = prediction['confidence']
                record.status = 'Completed'

                record.save()

            except Exception as error:
                print("CNN Prediction Error:", error)

                record.status = 'Pending'
                record.save()

            return redirect(
                'prediction_result',
                record_id=record.id
            )

    else:
        form = DetectionForm()

    return render(
        request,
        'detection/detection.html',
        {'form': form}
    )



def prediction_result(request, record_id):
    record = get_object_or_404(DetectionRecord, id=record_id)

    return render(
        request,
        'detection/results.html',
        {'record': record}
    )


def disease_info(request):
    return render(request, 'detection/disease_info.html')


def detection_history(request):
    records = DetectionRecord.objects.order_by('-created_at')

    return render(
        request,
        'detection/history.html',
        {'records': records}
    )


def about(request):
    return render(request, 'detection/about.html')
