from django.core.validators import BaseValidator
from django.utils.deconstruct import deconstructible


@deconstructible
class MinLengthValidator(BaseValidator):
    message = 'Значение "%(value)s" слишком короткое. Оно должно содержать не менее %(limit_value)d символов.'
    code = 'too_short'

    def clean(self, x):
        return len(x)

    def compare(self, a, b):
        return a < b


@deconstructible
class MaxLengthValidator(BaseValidator):
    message = 'Значение "%(value)s" слишком длинное. Оно должно содержать не более %(limit_value)d символов.'
    code = 'too_long'

    def clean(self, x):
        return len(x)

    def compare(self, a, b):
        return b < a
