<<<<<<< Updated upstream
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
=======
from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegisterForm, ActivityForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Activity
import calendar
from django.utils import timezone

def home(request):
    today = timezone.localdate()

    weeks = []
    month_calendar = calendar.Calendar(
        firstweekday=6
    ).monthdatescalendar(today.year, today.month)

    activities = []

    if request.user.is_authenticated:
        activities = Activity.objects.filter(
            user=request.user,
            start_time__year=today.year,
            start_time__month=today.month
        ).order_by('start_time')

    for week in month_calendar:
        week_days = []

        for day in week:
            day_activities = [
                activity for activity in activities
                if timezone.localtime(activity.start_time).date() == day
            ]

            week_days.append({
                'date': day,
                'in_month': day.month == today.month,
                'is_today': day == today,
                'activities': day_activities
            })

        weeks.append(week_days)

    return render(request, 'home.html', {
        'calendar_weeks': weeks,
        'calendar_month': calendar.month_name[today.month],
        'calendar_year': today.year,
        'calendar_activities': activities,
    })

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
             user = form.save()
             login(request, user)
             return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

@login_required
def activity_list(request):
    today = timezone.localdate()

    year = int(request.GET.get('year', today.year))
    month = int(request.GET.get('month', today.month))

    if month < 1 or month > 12:
        month = today.month
        year = today.year

    activities = Activity.objects.filter(
        user=request.user
    ).order_by('start_time')

    month_activities = activities.filter(
        start_time__year=year,
        start_time__month=month
    )

    weeks = []
    month_calendar = calendar.Calendar(
        firstweekday=6
    ).monthdatescalendar(year, month)

    for week in month_calendar:
        week_days = []

        for day in week:
            day_activities = [
                activity for activity in month_activities
                if timezone.localtime(activity.start_time).date() == day
            ]

            week_days.append({
                'date': day,
                'in_month': day.month == month,
                'is_today': day == today,
                'activities': day_activities
            })

        weeks.append(week_days)

    previous_month = month - 1
    previous_year = year

    if previous_month == 0:
        previous_month = 12
        previous_year -= 1

    next_month = month + 1
    next_year = year

    if next_month == 13:
        next_month = 1
        next_year += 1

    context = {
        'activities': activities,
        'weeks': weeks,
        'month_name': calendar.month_name[month],
        'year': year,
        'month': month,
        'today': today,
        'total_activities': activities.count(),
        'upcoming_activities': activities.filter(
            start_time__date__gte=today,
            is_completed=False
        ).count(),
        'completed_activities': activities.filter(
            is_completed=True
        ).count(),
        'previous_month': previous_month,
        'previous_year': previous_year,
        'next_month': next_month,
        'next_year': next_year,
    }

    return render(
        request,
        'activities/activity_list.html',
        context
    )


@login_required
def activity_add(request):
    if request.method == 'POST':
        form = ActivityForm(request.POST)

        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = request.user
            activity.save()
            return redirect('activity_list')
    else:
        form = ActivityForm()

    return render(request, 'activities/activity_form.html', {
        'form': form,
        'page_title': 'Add an Activity or Appointment'
    })


@login_required
def activity_edit(request, pk):
    activity = get_object_or_404(
        Activity, pk=pk, user=request.user
    )

    if request.method == 'POST':
        form = ActivityForm(request.POST, instance=activity)

        if form.is_valid():
            form.save()
            return redirect('activity_list')
    else:
        form = ActivityForm(instance=activity)

    return render(request, 'activities/activity_form.html', {
        'form': form,
        'page_title': 'Edit Activity or Appointment'
    })


@login_required
def activity_delete(request, pk):
    activity = get_object_or_404(
        Activity, pk=pk, user=request.user
    )

    if request.method == 'POST':
        activity.delete()
        return redirect('activity_list')

    return render(request, 'activities/activity_confirm_delete.html', {
        'activity': activity
    })
>>>>>>> Stashed changes
