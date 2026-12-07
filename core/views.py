import calendar
from datetime import date, datetime, time

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.contrib import messages
from django.http import HttpResponseBadRequest
from .models import CommunityMembership

from .models import (
    Activity,
    Post,
    Comment,
    JournalEntry,
    EmergencyContact,
)

from .forms import (
    ActivityForm,
    PostForm,
    CommentForm,
    JournalEntryForm,
    EmergencyContactForm,
)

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
    posts = Post.objects.select_related(
    'user'
).prefetch_related(
    'comments__user',
    'likes'
)
    
    return render(request, 'home.html', {
        'calendar_weeks': weeks,
        'calendar_month': calendar.month_name[today.month],
        'calendar_year': today.year,
        'calendar_activities': activities,
        'posts': posts,
        'post_form': PostForm(),
        'comment_form': CommentForm(),
    })

@login_required
def activity_list(request):
    today = timezone.localdate()

    try:
        year = int(request.GET.get('year', today.year))
        month = int(request.GET.get('month', today.month))

        if not 2 <= year <= 9998:
            raise ValueError

    except ValueError:
        year, month = today.year, today.month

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
                if timezone.localtime(
                    activity.start_time
                ).date() == day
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

    try:
        selected = date.fromisoformat(
            request.GET.get('day', '')
        )
    except ValueError:
        selected = None

    visible = month_activities

    if selected:
        visible = activities.filter(
            start_time__date=selected
        )

    status = request.GET.get('status', '')

    if status in ('pending', 'completed'):
        visible = visible.filter(
            is_completed=status == 'completed'
        )

    context = {
        'activities': visible,
        'selected': selected,
        'status': status,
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
        try:
            chosen = date.fromisoformat(
                request.GET.get('day', '')
            )

            initial = {
                'start_time': datetime.combine(
                    chosen, time(9)
                )
            }

        except ValueError:
            initial = {}

        form = ActivityForm(initial=initial)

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

# COMMUNITY FEATURES

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            messages.success(request, 'Your experience was shared!')

    return redirect('home')


@login_required
@require_POST
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': post.likes.filter(
                id=request.user.id
            ).exists(),
            'count': post.likes.count()
        })

    return redirect('home')


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()

    return redirect('home')


# PRIVATE RECOVERY JOURNAL

@login_required
def journal(request):
    if request.method == 'POST':
        form = JournalEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, 'Journal entry saved!')
            return redirect('journal')
    else:
        form = JournalEntryForm()

    entries = JournalEntry.objects.filter(user=request.user)

    return render(request, 'journal.html', {
        'form': form,
        'entries': entries,
    })


@login_required
@require_POST
def delete_journal_entry(request, pk):
    entry = get_object_or_404(
        JournalEntry,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        entry.delete()

    return redirect('journal')

@login_required
@require_POST
def activity_toggle(request, pk):
    activity = get_object_or_404(
        Activity,
        pk=pk,
        user=request.user
    )

    activity.is_completed = not activity.is_completed

    activity.save(
        update_fields=['is_completed']
    )

    return redirect('activity_list')

@login_required
def emergency_contact(request):
    contact = EmergencyContact.objects.filter(
        user=request.user
    ).first()

    if request.method == "POST":
        form = EmergencyContactForm(
            request.POST,
            instance=contact
        )

        if form.is_valid():
            contact = form.save(commit=False)
            contact.user = request.user
            contact.save()

            return redirect("emergency_contact")
    else:
        form = EmergencyContactForm(instance=contact)

    return render(
        request,
        "emergency_contact_form.html",
        {
            "form": form,
            "contact": contact
        }
    )


@login_required
@require_POST
def emergency_contact_delete(request):
    EmergencyContact.objects.filter(
        user=request.user
    ).delete()

    return redirect("emergency_contact")

# Explore Communities

COMMUNITIES = [
    {
        "slug": "broken_bones",
        "name": "Broken bones",
        "icon": "🦴",
        "description": "For the small steps between cast and comeback.",
        "about": "A place for honest conversations about fractures, casts, and getting back to everyday life."
    },
    {
        "slug": "sports",
        "name": "Sports injuries",
        "icon": "⚽",
        "description": "You're more than the activity you're missing.",
        "about": "Connect with others recovering from sports injuries and finding their way back to movement."
    },
    {
        "slug": "sprains",
        "name": "Sprains",
        "icon": "🩹",
        "description": "A place to share the everyday ups and downs.",
        "about": "Share your experiences, challenges, and small victories while recovering from sprains."
    },
    {
        "slug": "surgery",
        "name": "Surgery recovery",
        "icon": "✚",
        "description": "Find support before and after your procedure.",
        "about": "A supportive community for people preparing for or recovering from surgery."
    },
    {
        "slug": "muscle",
        "name": "Muscle injuries",
        "icon": "💪",
        "description": "Recovery is easier with people in your corner.",
        "about": "Connect with others recovering from muscle injuries at their own pace."
    },
    {
        "slug": "supporting",
        "name": "Supporting someone",
        "icon": "♡",
        "description": "Care and encouragement for those who care.",
        "about": "A space for friends, family members, and caregivers supporting someone's recovery."
    },
    {
        "slug": "general",
        "name": "General recovery",
        "icon": "🌱",
        "description": "Every recovery journey belongs here.",
        "about": "Share your experiences and celebrate progress with a supportive community."
    },
    {
        "slug": "chronic_pain",
        "name": "Chronic pain",
        "icon": "💚",
        "description": "Find support through the difficult days.",
        "about": "A welcoming space for people living with persistent pain to share experiences, encouragement, and everyday victories."
    },
    {
        "slug": "physical_therapy",
        "name": "Physical therapy",
        "icon": "🏃",
        "description": "Celebrate progress, one movement at a time.",
        "about": "Connect with others going through physical therapy, share rehabilitation milestones, and celebrate small improvements."
    },
]


def explore_communities(request):
    search = request.GET.get("q", "").strip()
    tab = request.GET.get("tab", "all")
    selected_slug = request.GET.get("community", "")

    if tab not in ("all", "mine"):
        tab = "all"

    joined_categories = set()

    if request.user.is_authenticated:
        joined_categories = set(
            CommunityMembership.objects.filter(
                user=request.user
            ).values_list("category", flat=True)
        )

    communities = []

    for item in COMMUNITIES:
        community = item.copy()

        community["member_count"] = (
            CommunityMembership.objects.filter(
                category=community["slug"]
            ).count()
        )

        community["joined"] = (
            community["slug"] in joined_categories
        )

        if tab == "mine" and not community["joined"]:
            continue

        if search:
            searchable = (
                community["name"] + " " +
                community["description"]
            ).lower()

            if search.lower() not in searchable:
                continue

        communities.append(community)

    selected = next(
        (
            community for community in communities
            if community["slug"] == selected_slug
        ),
        None
    )

    if selected is None and communities:
        selected = communities[0]

    posts = Post.objects.none()

    if selected:
        posts = Post.objects.filter(
            category=selected["slug"]
        ).select_related(
            "user", "user__profile"
        ).prefetch_related(
            "likes", "comments"
        ).order_by("-created_at")

    return render(request, "communities.html", {
        "communities": communities,
        "selected": selected,
        "posts": posts,
        "search": search,
        "tab": tab,
    })


@login_required
@require_POST
def toggle_community(request, category):
    valid_categories = {
        item["slug"] for item in COMMUNITIES
    }

    if category not in valid_categories:
        return HttpResponseBadRequest("Invalid community.")

    membership, created = (
        CommunityMembership.objects.get_or_create(
            user=request.user,
            category=category
        )
    )

    if not created:
        membership.delete()

    return redirect(
        f"/communities/?community={category}"
    )

@login_required
def edit_post(request, pk):
    item = get_object_or_404(
        Post,
        pk=pk,
        user=request.user
    )

    form = PostForm(
        request.POST if request.method == 'POST' else None,
        instance=item
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Changes saved!')
        return redirect('home')

    return render(request, 'edit_content.html', {
        'form': form,
        'page_title': 'Edit post',
        'cancel_url': 'home',
    })

@login_required
@require_POST
def delete_post(request, pk):
    item = get_object_or_404(
        Post,
        pk=pk,
        user=request.user
    )

    item.delete()

    messages.success(
        request,
        'Deleted successfully!'
    )

    return redirect('home')

@login_required
def edit_comment(request, pk):
    item = get_object_or_404(
        Comment,
        pk=pk,
        user=request.user
    )

    form = CommentForm(
        request.POST if request.method == 'POST' else None,
        instance=item
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Changes saved!')
        return redirect('home')

    return render(request, 'edit_content.html', {
        'form': form,
        'page_title': 'Edit comment',
        'cancel_url': 'home',
    })

@login_required
@require_POST
def delete_comment(request, pk):
    item = get_object_or_404(
        Comment,
        pk=pk,
        user=request.user
    )

    item.delete()

    messages.success(
        request,
        'Deleted successfully!'
    )

    return redirect('home')

@login_required
def edit_journal_entry(request, pk):
    item = get_object_or_404(
        JournalEntry,
        pk=pk,
        user=request.user
    )

    form = JournalEntryForm(
        request.POST if request.method == 'POST' else None,
        instance=item
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Changes saved!')
        return redirect('journal')

    return render(request, 'edit_content.html', {
        'form': form,
        'page_title': 'Edit journal entry',
        'cancel_url': 'journal',
    })

