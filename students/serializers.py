from rest_framework import serializers
from .models import Student 



# class StudentSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only = True)
#     name = serializers.CharField(max_length = 100)
#     email = serializers.EmailField()
#     age = serializers.IntegerField()

#     def create(self, validated_data):
#         return Student.objects.create(**validated_data)
    
#     def update(self ,instance , validated_data):
#         instance.name = validated_data.get('name' , instance.name)
#         instance.email = validated_data.get('email' , instance.email)
#         instance.age = validated_data.get('age' , instance.age)
#         instance.save()
#         return instance

   
#     def validated_email(self,value):
#         query_set = Student.objects.filter(email = value )

#         if self.instance:
#             query_set = query_set.exclude(id = self.instance.id)

#         if query_set.exists():
#             raise serializers.ValidationError("This email already exists")
#         return value
        

class StudentSerializer(serializers.ModelSerializer):
    class Meta :
        model = Student
        fields = '__all__'