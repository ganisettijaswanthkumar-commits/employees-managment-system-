from django.urls import reverse_lazy  # noqa: I001
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from.models import Employee


class EmployeeListView(ListView):
    model = Employee
    template_name ='employees/employees_list.html'
    context_object_name ='employees'
    paginate_by = 5

    def get_queryset(self):
        return Employee.objects.select_related('department').prefetch_related('skills').order_by('id')

# 2. DetailView
class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employees/employee_detail.html'
    context_object_name = 'employee'

    def get_queryset(self):
        return Employee.objects.select_related('department').prefetch_related('skills')

# 3. CreateView
class EmployeeCreateView(CreateView):
    model = Employee
    fields = ('name', 'email', 'department', 'skills', 'salary')
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employee_list')

# 4. UpdateView
class EmployeeUpdateView(UpdateView):
    model = Employee
    fields = ('name', 'email', 'department', 'skills', 'salary')
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employee_list')

# 5. DeleteView
class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'employees/employee_confirm_delete.html'
    success_url = reverse_lazy('employee_list')


    