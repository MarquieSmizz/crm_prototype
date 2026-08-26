from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import KundeForm
from .models import Kunde


class KundenListeView(LoginRequiredMixin, ListView):
    model = Kunde
    template_name = "crm/kundenliste.html"
    context_object_name = "kunden"
    paginate_by = 20

    def get_queryset(self):
        suchbegriff = self.request.GET.get("q", "").strip()
        queryset = Kunde.objects.all()

        if suchbegriff:
            queryset = queryset.filter(
                Q(firmenname__icontains=suchbegriff)
                | Q(vorname__icontains=suchbegriff)
                | Q(nachname__icontains=suchbegriff)
                | Q(email__icontains=suchbegriff)
                | Q(telefon__icontains=suchbegriff)
                | Q(ort__icontains=suchbegriff)
                | Q(plz__icontains=suchbegriff)
            )

        return queryset.order_by("kundenart", "nachname", "firmenname")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["suchbegriff"] = self.request.GET.get("q", "").strip()
        return context


class KundeDetailView(LoginRequiredMixin, DetailView):
    model = Kunde
    template_name = "crm/kunde_detail.html"
    context_object_name = "kunde"


class KundeAnlegenView(LoginRequiredMixin, CreateView):
    model = Kunde
    form_class = KundeForm
    template_name = "crm/kunde_form.html"

    def form_valid(self, form):
        messages.success(self.request, "Kunde wurde erfolgreich angelegt.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("kunde_detail", kwargs={"pk": self.object.pk})


class KundeBearbeitenView(LoginRequiredMixin, UpdateView):
    model = Kunde
    form_class = KundeForm
    template_name = "crm/kunde_form.html"
    context_object_name = "kunde"

    def form_valid(self, form):
        messages.success(self.request, "Kundendaten wurden erfolgreich gespeichert.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("kunde_detail", kwargs={"pk": self.object.pk})


class KundeLoeschenView(LoginRequiredMixin, DeleteView):
    model = Kunde
    template_name = "crm/kunde_bestaetigen_loeschen.html"
    context_object_name = "kunde"
    success_url = reverse_lazy("kundenliste")

    def form_valid(self, form):
        messages.success(self.request, "Kunde wurde gelöscht.")
        return super().form_valid(form)
