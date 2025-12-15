class CustomCsvReader:
    def __init__(self, file_path):
        self.file = open(file_path, 'r', encoding='utf-8')
        self.eof = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.eof:
            raise StopIteration

        row = []
        field = ''
        in_quotes = False

        while True:
            ch = self.file.read(1)

            if ch == '':
                self.eof = True
                if field or row:
                    row.append(field)
                    return row
                raise StopIteration

            if ch == '"':
                if in_quotes:
                    nxt = self.file.read(1)
                    if nxt == '"':
                        field += '"'
                    else:
                        in_quotes = False
                        if nxt:
                            self.file.seek(self.file.tell() - 1)
                else:
                    in_quotes = True

            elif ch == ',' and not in_quotes:
                row.append(field)
                field = ''

            elif ch == '\n' and not in_quotes:
                row.append(field)
                return row

            else:
                field += ch


class CustomCsvWriter:
    def __init__(self, file_path):
        self.file = open(file_path, 'w', encoding='utf-8')

    def _escape(self, field):
        field = str(field)
        if ',' in field or '"' in field or '\n' in field:
            field = field.replace('"', '""')
            field = f'"{field}"'
        return field

    def write_rows(self, rows):
        for row in rows:
            line = ','.join(self._escape(f) for f in row)
            self.file.write(line + '\n')

    def close(self):
        self.file.close()
