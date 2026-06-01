from django.db import models


# =========================
# CLIENT TYPES
# =========================
class ClientType(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "client_types"

    def __str__(self):
        return self.name


# =========================
# LOCATION
# =========================
class Country(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "countries"

    def __str__(self):
        return self.name


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="cities")
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "cities"

    def __str__(self):
        return self.name


class Address(models.Model):
    country = models.ForeignKey(Country, on_delete=models.PROTECT)
    city = models.ForeignKey(City, on_delete=models.PROTECT)

    street = models.CharField(max_length=255, blank=True, null=True)
    building_number = models.CharField(max_length=20)

    class Meta:
        db_table = "addresses"


# =========================
# COMPANY (OWNER OF SYSTEM)
# =========================
class Company(models.Model):
    name = models.CharField(max_length=255)
    nip = models.CharField(max_length=10)
    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True)

    invoice_prefix = models.CharField(max_length=50, default="1/2026")
    vat_rate_default = models.DecimalField(max_digits=5, decimal_places=2, default=23)

    logo = models.ImageField(upload_to="storage/logos/", blank=True, null=True)

    class Meta:
        db_table = "companies"

    def __str__(self):
        return self.name


# =========================
# CLIENTS (CRM LIGHT)
# =========================
class Client(models.Model):
    TYPE_CHOICES = (
        ("company", "Company"),
        ("individual", "Individual"),
    )

    client_type = models.CharField(max_length=20, choices=TYPE_CHOICES)

    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)

    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, blank=True)

    nip = models.CharField(max_length=10, blank=True, null=True)
    regon = models.CharField(max_length=9, blank=True, null=True)
    krs = models.CharField(max_length=10, blank=True, null=True)

    has_vat = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "clients"

    def __str__(self):
        return self.name


# =========================
# INVOICE (CORE)
# =========================
class Invoice(models.Model):
    STATUS_CHOICES = (
        ("draft", "Draft"),
        ("sent", "Sent"),
        ("paid", "Paid"),
        ("overdue", "Overdue"),
    )

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="invoices")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="invoices")

    number = models.CharField(max_length=50, unique=True)

    issue_date = models.DateField()
    due_date = models.DateField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")

    total_net = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_gross = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "invoices"


# =========================
# INVOICE ITEMS
# =========================
class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="items")

    name = models.CharField(max_length=255)

    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    vat_rate = models.DecimalField(max_digits=5, decimal_places=2, default=23)

    class Meta:
        db_table = "invoice_items"