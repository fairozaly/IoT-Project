"""Select the GPIO implementation for the current machine."""


class _MockGPIO:
    """Small RPi.GPIO-compatible mock for machines without GPIO hardware."""

    BCM = "BCM"
    OUT = "OUT"
    HIGH = 1
    LOW = 0

    def setwarnings(self, *_args, **_kwargs):
        pass

    def setmode(self, *_args, **_kwargs):
        pass

    def setup(self, *_args, **_kwargs):
        pass

    def output(self, *_args, **_kwargs):
        pass


try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    GPIO = _MockGPIO()
