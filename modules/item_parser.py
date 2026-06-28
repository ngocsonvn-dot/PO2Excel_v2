import re

class ItemParser:

    def clean(self, text):
        return re.sub(r'\s+', ' ', text).strip()

    def is_item_line(self, line):

        # phải có ít nhất 2 số lớn (qty + total)
        nums = re.findall(r'[\d,]+', line)

        # item line luôn có >= 3 số (qty, unit_price, total)
        return len(nums) >= 3

    def parse(self, line):

        line = self.clean(line)

        # bỏ index đầu dòng (1,2,3,...)
        line = re.sub(r'^\d+\s+', '', line)

        nums = re.findall(r'[\d,]+', line)

        if len(nums) < 3:
            return None

        try:
            qty = float(nums[0])
            unit_price = int(nums[1].replace(',', ''))
            total = int(nums[2].replace(',', ''))
        except:
            return None

        # QUAN TRỌNG: tách name bằng cách remove số nhưng giữ ký tự *
        name = re.sub(r'\d[\d,\.]*', ' ', line)
        name = re.sub(r'\s+', ' ', name).strip()

        return {
            "name": name,
            "qty": qty,
            "unit_price": unit_price,
            "total": total
        }

    def extract_items(self, text):

        lines = text.split('\n')
        items = []

        for line in lines:

            line = line.strip()

            # filter nhanh: phải có số
            if not re.search(r'\d', line):
                continue

            parsed = self.parse(line)

            if parsed:
                # filter noise (PO header / footer)
                if parsed["qty"] > 0 and parsed["total"] > 0:
                    items.append(parsed)

        return items