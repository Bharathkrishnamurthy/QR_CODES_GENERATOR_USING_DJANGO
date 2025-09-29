import qrcode
from io import BytesIO
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def generate_qr(request):
    if request.method == "POST":
        data = None

        # Get URL from form
        if "url" in request.POST and request.POST["url"]:
            data = request.POST["url"]

        # Or get uploaded file name
        elif "file" in request.FILES:
            file = request.FILES["file"]
            data = file.name  # You can replace this with actual storage link

        if not data:
            return HttpResponse("No data provided", status=400)

        # Generate QR code
        qr_img = qrcode.make(data)
        buffer = BytesIO()
        qr_img.save(buffer, format="PNG")
        buffer.seek(0)

        # Return raw PNG so fetch(...).blob() works
        return HttpResponse(buffer.getvalue(), content_type="image/png")

    return HttpResponse("Invalid request", status=400)
