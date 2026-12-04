
from rest_framework import serializers
from datetime import datetime

from admission.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    student = serializers.StringRelatedField(read_only=True)
    course = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id","student","course","created_at","updated_at"]

    def validate(self,validated_data):
    
            enrollment_date = validated_data.get("enrollment_date")
    
            if enrollment_date<datetime.today().date():
    
                raise serializers.ValidationError("Please enter a valid date")
    
            return validated_data