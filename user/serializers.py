from rest_framework import serializers

class JoySerializer(serializers.Serializer):
    Age = serializers.IntegerField()
    Address = serializers.CharField()

    def validate_Age(self, value):
        if value < 18:
            raise serializers.ValidationError("Age must be 18 and above")
        if value > 80:
            raise serializers.ValidationError("Age can not above 80")
        return value