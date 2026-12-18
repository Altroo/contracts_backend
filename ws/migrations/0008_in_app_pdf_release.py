from django.db import migrations


def record_release(apps, schema_editor):
    entries = apps.get_model("ws", "ChangelogEntry").objects.using(
        schema_editor.connection.alias
    )
    entry, _ = entries.get_or_create(
        date="2026-12-18",
        defaults={
            "version": "2.12.9",
            "title_fr": "Aperçu et impression des contrats PDF",
            "title_en": "Contract PDF preview and printing",
            "changes_fr": (
                "Les contrats PDF s’ouvrent dans la fenêtre active depuis la liste et la fiche "
                "du contrat, dans le navigateur ou l’application installée.\n"
                "Imprimez ou téléchargez le PDF depuis l’aperçu."
            ),
            "changes_en": (
                "Contract PDFs open in the current window from the list and contract details, "
                "in the browser and the installed app.\n"
                "Print or download the PDF from its preview."
            ),
            "is_published": False,
        },
    )
    if entry.version != "2.12.9":
        raise ValueError("Another changelog entry already exists for this release date")


class Migration(migrations.Migration):
    dependencies = [("ws", "0007_internal_model_fallback")]
    operations = [migrations.RunPython(record_release, migrations.RunPython.noop)]
