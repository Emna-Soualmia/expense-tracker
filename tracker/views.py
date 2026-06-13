from django.shortcuts import render, redirect, get_object_or_404
from .forms import ExpenseForm
from .models import Expense
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    return render(request, "tracker/home.html")


@login_required
def add_expense(request):
    if request.method == "POST":
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()

            return redirect("expenses")

    else:
        form = ExpenseForm()

    return render(
        request,
        "tracker/add_expense.html",
        {"form": form}
    )


@login_required
def view_expenses(request):
    expenses = Expense.objects.filter(user=request.user)

    category = request.GET.get("category")
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    if category:
        expenses = expenses.filter(category__icontains=category)

    if start_date:
        expenses = expenses.filter(date__gte=start_date)

    if end_date:
        expenses = expenses.filter(date__lte=end_date)

    return render(
        request,
        "tracker/view_expenses.html",
        {"expenses": expenses}
    )


@login_required
def delete_expense(request, expense_id):
    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )
    expense.delete()

    return redirect("expenses")


@login_required
def edit_expense(request, expense_id):
    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )

    if request.method == "POST":
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            updated = form.save(commit=False)
            updated.user = request.user
            updated.save()
            return redirect("expenses")

    else:
        form = ExpenseForm(instance=expense)

    return render(
        request,
        "tracker/edit_expense.html",
        {"form": form}
    )


@login_required
def summary(request):
    data = (
        Expense.objects
        .filter(user=request.user)
        .values("category")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    return render(
        request,
        "tracker/summary.html",
        {"data": data}
    )


@login_required
def monthly_summary(request):
    data = (
        Expense.objects
        .filter(user=request.user)
        .annotate(month=TruncMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    return render(
        request,
        "tracker/monthly_summary.html",
        {"data": data}
    )