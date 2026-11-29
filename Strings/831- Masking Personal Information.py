class Solution:
    def maskPII(self, s: str) -> str:
        if "@" in s:
            name, domain = s.split('@')

            name = name.lower()
            domain = domain.lower()

            return name[0] + "*****" + name[-1] + '@' + domain
        digits = ''.join(ch for ch in s if ch.isdigit())

        local = digits[-10:]
        country = len(digits) - 10

        if country == 0:
            return "***-***-" + local[-4:]

        return "+" + "*" * country + "-***-***-" + local[-4:]    
        
