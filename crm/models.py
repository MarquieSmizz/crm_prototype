from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q


class Kunde(models.Model):
    class Kundenart(models.TextChoices):
        UNTERNEHMEN = "unternehmen", "Unternehmen"
        PRIVATPERSON = "privatperson", "Privatperson"

    class Anrede(models.TextChoices):
        HERR = "herr", "Herr"
        FRAU = "frau", "Frau"
        DIVERS = "divers", "Divers"
        KEINE_ANGABE = "keine_angabe", "Keine Angabe"

    kundenart = models.CharField(
        max_length=20,
        choices=Kundenart,
    )
    anrede = models.CharField(
        max_length=20,
        choices=Anrede,
        blank=True,
    )
    firmenname = models.CharField(max_length=150, blank=True)
    vorname = models.CharField(max_length=100, blank=True)
    nachname = models.CharField(max_length=100, blank=True)

    strasse = models.CharField(max_length=150)
    hausnummer = models.CharField(max_length=20)
    plz = models.CharField(max_length=10)
    ort = models.CharField(max_length=100)
    land = models.CharField(max_length=100, default="Deutschland")

    email = models.EmailField(blank=True)
    telefon = models.CharField(max_length=50, blank=True)

    erstellt_am = models.DateTimeField(auto_now_add=True)
    aktualisiert_am = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kunde"
        verbose_name_plural = "Kunden"
        ordering = ["nachname", "firmenname"]
        constraints = [
            models.CheckConstraint(
                condition=Q(email__gt="") | Q(telefon__gt=""),
                name="kunde_email_oder_telefon",
            ),
        ]

    def clean(self):
        super().clean()
        fehler = {}

        if self.kundenart == self.Kundenart.UNTERNEHMEN and not self.firmenname:
            fehler["firmenname"] = "Für Unternehmen ist ein Firmenname erforderlich."

        if self.kundenart == self.Kundenart.PRIVATPERSON:
            if not self.anrede:
                fehler["anrede"] = "Für Privatpersonen ist eine Anrede erforderlich."
            if not self.vorname:
                fehler["vorname"] = "Für Privatpersonen ist ein Vorname erforderlich."
            if not self.nachname:
                fehler["nachname"] = "Für Privatpersonen ist ein Nachname erforderlich."

        if not self.email and not self.telefon:
            fehler["email"] = "Mindestens E-Mail oder Telefonnummer muss angegeben werden."
            fehler["telefon"] = "Mindestens E-Mail oder Telefonnummer muss angegeben werden."

        if fehler:
            raise ValidationError(fehler)

    def __str__(self):
        if self.kundenart == self.Kundenart.UNTERNEHMEN:
            return self.firmenname
        return f"{self.vorname} {self.nachname}"
