class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen = set()
        n = len(emails)
        for email in emails:
            local_name, domain_name = email.split("@")

            # processing local_name
            local_name = local_name.replace(".", "")
            for i in range(len(local_name)):
                if local_name[i] == "+":
                    local_name = local_name[0:i]
                    break

            if (local_name, domain_name) in seen:
                n -= 1
            else:
                seen.add((local_name, domain_name))    

        return n