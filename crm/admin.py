from django.contrib import admin

from .models import Kunde


@admin.register(Kunde)
class KundeAdmin(admin.ModelAdmin):
    list_display = (
        "anzeigename",
        "kundenart",
        "ort",
        "email",
        "telefon",
        "aktualisiert_am",
    )
    list_filter = ("kundenart", "ort", "land")
    search_fields = (
        "firmenname",
        "vorname",
        "nachname",
        "email",
        "telefon",
        "ort",
        "plz",
    )
    ordering = ("kundenart", "nachname", "firmenname")
    readonly_fields = ("erstellt_am", "aktualisiert_am")

    fieldsets = (
        (
            "Kundenart",
            {
                "fields": ("kundenart",),
            },
        ),
        (
            "Name",
            {
                "fields": (
                    "firmenname",
                    ("anrede", "vorname", "nachname"),
                ),
            },
        ),
        (
            "Adresse",
            {
                "fields": (
                    ("strasse", "hausnummer"),
                    ("plz", "ort"),
                    "land",
                ),
            },
        ),
        (
            "Kontakt",
            {
                "fields": ("email", "telefon"),
            },
        ),
        (
            "Systeminformationen",
            {
                "fields": ("erstellt_am", "aktualisiert_am"),
            },
        ),
    )

    @admin.display(description="Kunde", ordering="firmenname")
    def anzeigename(self, obj):
        if obj.kundenart == Kunde.Kundenart.UNTERNEHMEN:
            return obj.firmenname
        return f"{obj.vorname} {obj.nachname}"
