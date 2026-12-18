from django.shortcuts import render, redirect, get_object_or_404
from .models import JobApplication
from .forms import JobApplicationForm


def dashboard_view(request):
	# getting all jobs from the database with newest job first
	jobs = JobApplication.objects.all().order_by("-date_applied")

	# calculating quick stats for jobs
	total_applied = jobs.count()
	active_interviews = jobs.filter(status="Interview").count()
	total_offers = jobs.filter(status="Offer").count()

	# packing everything in a context dict
	context = {
		"jobs": jobs,
		"total_applied": total_applied,
		"active_interviews": active_interviews,
		"total_offers": total_offers,
	}

	# render the dashboard html file
	return render(request, "tracker/dashboard.html", context)


def add_job_view(request):
	# If the user clicks "Save Job" (Submitting data)
	if request.method == 'POST':
		form = JobApplicationForm(request.POST)
		if form.is_valid():
			form.save() # Instantly saves the data to the SQLite database
			return redirect('dashboard') # Redirects back to the home page URL
	# If the user is just opening the page (Viewing empty form)
	else:
		form = JobApplicationForm()
	
	return render(request, 'tracker/job_form.html', {'form': form})


def update_job_view(request, pk):
	job = get_object_or_404(JobApplication, pk=pk)
	if (request.method == 'POST'):
		form = JobApplicationForm(request.POST, instance=job)
		if (form.is_valid()):
			form.save()
			return redirect("dashboard")
	else:
		form = JobApplicationForm(instance=job)

	return render(request, "tracker/job_form.html", {"form": form})


def delete_job_view(request, pk):
	job = get_object_or_404(JobApplication, pk=pk)
	if (request.method == 'POST'):
		job.delete()
	return redirect("dashboard")
