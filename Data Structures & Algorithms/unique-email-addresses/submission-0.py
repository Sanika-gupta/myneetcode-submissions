class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        # use hashset to eliminate duplicates
        uniq = set()
        for e in emails:
            local , domain = e.split("@")
            # simplify local as well , there could be multiple +
            local = local.split("+")[0]
            # remove all periods .
            local = local.replace(".","")
            uniq.add((local,domain))
        return len(uniq)