#!/usr/bin/env python3
"""
Direct test to import and verify the controller module loads correctly.
"""

import sys
sys.path.insert(0, '/home/odoo/odoo19')
sys.path.insert(0, '/home/odoo/odoo19/addons')

try:
    print("=" * 80)
    print("Testing direct import of controller...")
    print("=" * 80)

    from website_group_order.controllers import main

    print("✓ Successfully imported")
    print(f"✓ WebsiteGroupOrder exists: {hasattr(main, 'WebsiteGroupOrder')}")

    if hasattr(main, 'WebsiteGroupOrder'):
        cls = main.WebsiteGroupOrder
        print(f"✓ pay_with_group_code exists: {hasattr(cls, 'pay_with_group_code')}")

        if hasattr(cls, 'pay_with_group_code'):
            import inspect
            source = inspect.getsource(cls.pay_with_group_code)
            print("\nACTUAL SOURCE CODE:")
            print(source[:500])

except Exception as e:
    print(f"✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
