from rest_framework import serializers
from user.models import STATES, GENDER, User, TYPE

class SignupSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    password = serializers.CharField(min_length=5, max_length=50, write_only=True)
    phone_number = serializers.CharField(min_length=14, max_length= 14)
    state_of_origin = serializers.ChoiceField(choices=[x[0] for x in STATES])
    gender = serializers.ChoiceField(choices=[x[0] for x in GENDER])
    type = serializers.ChoiceField(choices=[x[0] for x in TYPE])
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "password", "phone_number", "state_of_origin", "gender", "create_at", "type", "update_at"]



def validate(self, attrs):
    email = attrs.get('email').lower()
    first_name = attrs.get('first_name')
    last_name = attrs.get('last_name')
    phone_number = attrs.get('phone_number')
    if not first_name.isalpha():
        raise serializers.ValidationError("First name must contain only letters.")
    if not last_name.isalpha():
        raise serializers.ValidationError("Last name must contain only letters.")
    if not phone_number.isdigit():
        raise serializers.ValidationError("phone_number number must contain only digits.")
    attrs['email'] = email
    return attrs


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(min_length=5, max_length=50, write_only=True)
















#def validate_first_name(self, value):
 #   if not value.isalpha():
  #      raise serializers.ValidationError("First name must contain only letters.")
   # return value        