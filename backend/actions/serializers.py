from rest_framework import serializers

class ActionSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    action = serializers.CharField(max_length=255)
    date = serializers.DateField()          # "YYYY-MM-DD" ("2025-01-08")
    points = serializers.IntegerField(min_value=0)
