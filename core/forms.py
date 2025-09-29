from django import forms
from .models import Project, Task, Note, Attachment


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description']


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title','notes','due_date','status','priority','tags']


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title','content']


class AttachmentForm(forms.ModelForm):
    class Meta:
        model = Attachment
        fields = ['file','project','task']

class LoginForm(forms.Form):
    username = forms.CharField(label="Tên đăng nhập")
    password = forms.CharField(widget=forms.PasswordInput, label="Mật khẩu")