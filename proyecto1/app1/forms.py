from django import forms
from .models import ProgramaAcademico, SolicitudHomologacion


class ProgramaAcademicoForm(forms.ModelForm):
    class Meta:
        model = ProgramaAcademico
        fields = ['materia', 'año_vigencia', 'archivo_pdf']

    def clean_archivo_pdf(self):
        archivo = self.cleaned_data.get('archivo_pdf')
        if archivo and not archivo.name.lower().endswith('.pdf'):
            raise forms.ValidationError('El archivo adjunto debe estar en formato PDF.')
        return archivo


class SolicitudHomologacionForm(forms.ModelForm):
    class Meta:
        model = SolicitudHomologacion
        fields = [
            'institucion_origen',
            'carrera_origen',
            'analitico_pdf',
            'programa_origen_pdf',
            'observaciones_alumno',
        ]

    def clean_analitico_pdf(self):
        archivo = self.cleaned_data.get('analitico_pdf')
        if archivo and not archivo.name.lower().endswith('.pdf'):
            raise forms.ValidationError('El Certificado Analítico debe ser un archivo en formato PDF.')
        return archivo

    def clean_programa_origen_pdf(self):
        archivo = self.cleaned_data.get('programa_origen_pdf')
        if archivo and not archivo.name.lower().endswith('.pdf'):
            raise forms.ValidationError('El Programa de la materia de origen debe ser un archivo en formato PDF.')
        return archivo


class EvaluacionDictamenForm(forms.Form):
    RESULTADOS = [
        ('APROBADA', 'Aprobada'),
        ('RECHAZADA', 'Rechazada'),
    ]
    resultado = forms.ChoiceField(choices=RESULTADOS)
    observaciones = forms.CharField(
        widget=forms.Textarea,
        error_messages={'required': 'Las observaciones y fundamentación son obligatorias.'}
    )