from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    content = forms.CharField(
        label='Enter Task', 
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Add Task here...'
            }
        )
    )
    description = forms.CharField(
        label = 'Description',
        required = False,
        widget = forms.Textarea(
            attrs = {
                'placeholder': 'Add Description',
                'rows': 3,
            }
        )
    )

    class Meta:
        model = Task
        fields = ['content', 'description']

class UpdateTaskForm(forms.ModelForm):
    content = forms.CharField(
        label='Edit Task', widget=forms.TextInput(attrs={}))

    class Meta:
        model = Task
        fields = ['content', 'description', 'complete']