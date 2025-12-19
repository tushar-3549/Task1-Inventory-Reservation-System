
# Task 1 – Inventory Reservation System

## Run
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py test

## Cleanup (cron)
*/5 * * * * python manage.py expire_reservations



**Create sample product**

`python manage.py shell`

```
from inventory.models import Product
p = Product.objects.create(
    name="Demo Product",
    total_stock=5,
    available_stock=5,
    reserved_stock=0
)
p.id   # note down the ID
exit()
```

**Reserve stock via shell**

`python manage.py shell`

```
from inventory.services import reserve_stock
from inventory.models import Product

# 1 unit reserve
reserve_stock(product_id=1, quantity=1)

p = Product.objects.get(id=1)
print(p.available_stock, p.reserved_stock)
# Output: 4 1
```

- Reservation logic + DB locking validate done

**Expire reservations**

Management command run:

python manage.py expire_reservations


Then check stock:

```
from inventory.models import Product
p = Product.objects.get(id=1)
print(p.available_stock, p.reserved_stock)
# Output: 5 0
```


Run tests:
`python manage.py test`

