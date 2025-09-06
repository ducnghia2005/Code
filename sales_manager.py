import argparse
import json
import os
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

DATA_FILE = 'data.json'


def load_data() -> Dict[str, Any]:
    if not os.path.exists(DATA_FILE):
        return {'products': [], 'sales': []}
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data: Dict[str, Any]) -> None:
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_product(name: str, price: float, stock: int) -> None:
    data = load_data()
    product_id = len(data['products']) + 1
    data['products'].append({'id': product_id, 'name': name, 'price': price, 'stock': stock})
    save_data(data)
    print(f"Đã thêm sản phẩm {name} với ID {product_id}.")


def list_products() -> None:
    data = load_data()
    if not data['products']:
        print('Chưa có sản phẩm nào.')
        return
    for p in data['products']:
        print(f"ID: {p['id']} - {p['name']} - Giá: {p['price']} - Tồn kho: {p['stock']}")


def record_sale(product_id: int, quantity: int) -> None:
    data = load_data()
    products = data['products']
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        print('Không tìm thấy sản phẩm.')
        return
    if product['stock'] < quantity:
        print('Không đủ tồn kho.')
        return
    product['stock'] -= quantity
    sale_id = len(data['sales']) + 1
    total = product['price'] * quantity
    data['sales'].append({'id': sale_id, 'product_id': product_id, 'quantity': quantity, 'total': total})
    save_data(data)
    print(f"Đã ghi nhận bán {quantity} sản phẩm {product['name']} với tổng {total}.")


def list_sales() -> None:
    data = load_data()
    if not data['sales']:
        print('Chưa có đơn bán hàng.')
        return
    for s in data['sales']:
        print(f"ID: {s['id']} - Sản phẩm ID: {s['product_id']} - Số lượng: {s['quantity']} - Tổng: {s['total']}")


parser = argparse.ArgumentParser(description='Ứng dụng quản lý bán hàng đơn giản.')
subparsers = parser.add_subparsers(dest='command')

add_prod = subparsers.add_parser('them-san-pham', help='Thêm sản phẩm mới.')
add_prod.add_argument('ten', help='Tên sản phẩm')
add_prod.add_argument('gia', type=float, help='Giá sản phẩm')
add_prod.add_argument('ton', type=int, help='Số lượng tồn kho')

list_prod = subparsers.add_parser('danh-sach-san-pham', help='Liệt kê các sản phẩm.')

record = subparsers.add_parser('ban-hang', help='Ghi nhận bán hàng.')
record.add_argument('id_san_pham', type=int, help='ID sản phẩm')
record.add_argument('so_luong', type=int, help='Số lượng bán')

list_s = subparsers.add_parser('danh-sach-ban-hang', help='Liệt kê các đơn bán hàng.')


def main():
    args = parser.parse_args()
    if args.command == 'them-san-pham':
        add_product(args.ten, args.gia, args.ton)
    elif args.command == 'danh-sach-san-pham':
        list_products()
    elif args.command == 'ban-hang':
        record_sale(args.id_san_pham, args.so_luong)
    elif args.command == 'danh-sach-ban-hang':
        list_sales()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
