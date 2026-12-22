class Solution:
    def compress(self, chars: List[str]) -> int:
        read = 0
        write = 0

        while read < len(chars):
            group_char = chars[read]
            group_start = read

            while read < len(chars) and chars[read] == group_char:
                read += 1
            
            group_count = read - group_start
            chars[write] = group_char
            write += 1

            if group_count > 1:
                for digit in str(group_count):
                    chars[write] = digit
                    write += 1

        return write            
            
        