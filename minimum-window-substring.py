class Solution:
    def matchingFreqs(self, tFreqs, sFreqs):
        for k in tFreqs:
            if k not in sFreqs: return False
            if sFreqs[k] < tFreqs[k]: return False
        return True


    def minWindow(self, s: str, t: str) -> str:
        l = 0
        r = len(t)
        if len(s) < len(t): return ""
        import collections
        tFreqs = collections.defaultdict(int)
        sFreqs = collections.defaultdict(int)
        for c in t:
            tFreqs[c] += 1
        for i in range(len(t)):
            c = s[i]
            sFreqs[c] += 1
        min_len = len(s) + 1
        minL = 0
        minR = 0
        while True:
            # check if frequencies match, update the window if necessary
            matching_freqs = self.matchingFreqs(tFreqs, sFreqs)
            if matching_freqs:
                # capture the sides of the window
                if min_len > (r - l):
                    minL = l
                    minR = r
                    min_len = r - l
                # decrease the window
                sFreqs[s[l]] -= 1
                l += 1
                if l >= r: break
            else:
                # increase the window
                if r >= len(s): break
                sFreqs[s[r]] += 1
                r += 1
        return s[minL:minR]
                

        
