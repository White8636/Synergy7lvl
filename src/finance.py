"""Учебный калькулятор заказа. Не проводит платежи и не заменяет бухгалтерский учет."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import argparse
import json
from pathlib import Path

CENT = Decimal("0.01")

def money(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)

@dataclass(frozen=True)
class Order:
    services: Decimal
    transport: Decimal = Decimal("0")
    discount: Decimal = Decimal("0")
    cashless: bool = False
    partner_fraction: Decimal = Decimal("0")
    fee_fraction: Decimal = Decimal("0.08")

def calculate(order: Order) -> dict:
    services, transport, discount = map(money, (order.services, order.transport, order.discount))
    share, fee = Decimal(str(order.partner_fraction)), Decimal(str(order.fee_fraction))
    if services < 0 or transport < 0 or discount < 0 or discount > services:
        raise ValueError("Некорректная сумма услуг, транспорта или скидки")
    if not (Decimal("0") <= share <= Decimal("1")) or not (Decimal("0") <= fee <= Decimal("1")):
        raise ValueError("Доли должны находиться в интервале от 0 до 1")
    service_after_discount = money(services - discount)
    customer_total = money(service_after_discount + transport)
    bank_fee = money(customer_total * fee) if order.cashless else money(0)
    partner_payment = money(service_after_discount * share)
    owner_before_expenses = money(customer_total - bank_fee - partner_payment)
    return {
        "service_after_discount": str(service_after_discount),
        "customer_total": str(customer_total),
        "cashless_deduction": str(bank_fee),
        "partner_payment": str(partner_payment),
        "owner_before_expenses": str(owner_before_expenses),
    }

def main():
    parser = argparse.ArgumentParser(description="Учебный финансовый калькулятор")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(calculate(Order(**data)), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
