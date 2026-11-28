class Solution:
    def compress(self, chars: List[str]) -> int:
        read_pointer = 0
        write_pointer = 0

        while read_pointer < len(chars):
            group_character = chars[read_pointer]
            group_start = read_pointer

            while (
                read_pointer < len(chars)
                and chars[read_pointer] == group_character
            ):
                read_pointer += 1

            group_count = read_pointer - group_start

            chars[write_pointer] = group_character
            write_pointer += 1

            if group_count > 1:
                for digit in str(group_count):
                    chars[write_pointer] = digit
                    write_pointer += 1

        return write_pointer