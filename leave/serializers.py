from rest_framework import serializers
from .models import LeaveRequest



class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.username", read_only=True)
    manager_name = serializers.CharField(source="manager.username", read_only=True)

    class Meta:
        model = LeaveRequest
        fields = [
            "id", "employee", "employee_name",
            "leave_type", "start_date", "end_date", "reason",
            "status", "manager", "manager_name", "created_at"
        ]
        read_only_fields = ["status", "manager"]
