# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,79,497,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,1,0,5,0,54,
        8,0,10,0,12,0,57,9,0,1,0,1,0,1,1,3,1,62,8,1,1,1,3,1,65,8,1,1,1,3,
        1,68,8,1,1,1,1,1,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,4,5,4,80,8,4,10,4,
        12,4,83,9,4,1,4,3,4,86,8,4,1,5,3,5,89,8,5,1,5,1,5,1,5,1,5,1,5,1,
        5,3,5,97,8,5,1,5,1,5,1,5,3,5,102,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,5,5,113,8,5,10,5,12,5,116,9,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,3,5,129,8,5,1,5,3,5,132,8,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,148,8,5,1,5,1,5,3,5,152,
        8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,3,5,175,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,
        183,8,5,10,5,12,5,186,9,5,1,5,1,5,1,5,1,5,5,5,192,8,5,10,5,12,5,
        195,9,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,204,8,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,5,5,215,8,5,10,5,12,5,218,9,5,1,5,1,5,3,5,222,
        8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,3,5,245,8,5,1,5,3,5,248,8,5,1,5,1,5,1,5,
        1,5,1,5,1,5,3,5,256,8,5,1,5,3,5,259,8,5,1,5,1,5,1,5,1,5,1,5,3,5,
        266,8,5,1,6,1,6,1,6,5,6,271,8,6,10,6,12,6,274,9,6,1,7,1,7,3,7,278,
        8,7,1,8,1,8,1,9,1,9,1,9,5,9,285,8,9,10,9,12,9,288,9,9,1,10,3,10,
        291,8,10,1,10,1,10,3,10,295,8,10,1,11,1,11,1,11,5,11,300,8,11,10,
        11,12,11,303,9,11,1,12,1,12,1,12,1,12,1,13,1,13,1,13,3,13,312,8,
        13,5,13,314,8,13,10,13,12,13,317,9,13,1,14,1,14,1,14,3,14,322,8,
        14,1,14,1,14,3,14,326,8,14,1,15,1,15,1,15,1,15,1,15,3,15,333,8,15,
        1,16,1,16,1,16,1,16,1,16,3,16,340,8,16,1,16,1,16,1,17,1,17,1,17,
        3,17,347,8,17,1,18,1,18,1,18,1,18,5,18,353,8,18,10,18,12,18,356,
        9,18,1,18,1,18,1,19,1,19,1,19,1,19,1,20,1,20,1,20,1,20,1,20,1,20,
        1,20,1,20,1,20,1,20,3,20,374,8,20,1,20,1,20,1,20,1,20,3,20,380,8,
        20,1,21,1,21,1,21,5,21,385,8,21,10,21,12,21,388,9,21,1,22,1,22,1,
        22,3,22,393,8,22,1,23,1,23,1,23,1,23,1,23,5,23,400,8,23,10,23,12,
        23,403,9,23,1,23,1,23,1,23,1,23,1,23,3,23,410,8,23,1,23,1,23,3,23,
        414,8,23,1,23,1,23,1,23,1,23,1,23,3,23,421,8,23,1,23,1,23,1,23,1,
        23,1,23,3,23,428,8,23,1,24,1,24,1,24,1,24,3,24,434,8,24,1,24,1,24,
        1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,
        5,24,451,8,24,10,24,12,24,454,9,24,1,25,1,25,1,25,1,25,1,25,1,25,
        1,25,1,25,1,25,1,25,1,25,1,25,1,25,3,25,469,8,25,1,25,3,25,472,8,
        25,1,25,1,25,1,25,3,25,477,8,25,1,25,1,25,3,25,481,8,25,1,25,1,25,
        1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,3,25,495,8,25,
        1,25,0,1,48,26,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,
        36,38,40,42,44,46,48,50,0,12,2,0,2,2,34,34,1,0,7,8,1,0,22,23,2,0,
        27,27,31,31,2,0,68,68,75,75,2,0,43,43,75,75,2,0,50,50,53,54,1,0,
        51,52,1,0,53,54,1,0,55,60,1,0,47,48,2,0,47,47,75,75,587,0,55,1,0,
        0,0,2,61,1,0,0,0,4,71,1,0,0,0,6,73,1,0,0,0,8,76,1,0,0,0,10,265,1,
        0,0,0,12,267,1,0,0,0,14,277,1,0,0,0,16,279,1,0,0,0,18,281,1,0,0,
        0,20,294,1,0,0,0,22,296,1,0,0,0,24,304,1,0,0,0,26,308,1,0,0,0,28,
        325,1,0,0,0,30,327,1,0,0,0,32,334,1,0,0,0,34,346,1,0,0,0,36,348,
        1,0,0,0,38,359,1,0,0,0,40,379,1,0,0,0,42,381,1,0,0,0,44,389,1,0,
        0,0,46,427,1,0,0,0,48,433,1,0,0,0,50,494,1,0,0,0,52,54,3,2,1,0,53,
        52,1,0,0,0,54,57,1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,56,58,1,0,0,
        0,57,55,1,0,0,0,58,59,5,0,0,1,59,1,1,0,0,0,60,62,3,4,2,0,61,60,1,
        0,0,0,61,62,1,0,0,0,62,64,1,0,0,0,63,65,3,6,3,0,64,63,1,0,0,0,64,
        65,1,0,0,0,65,67,1,0,0,0,66,68,3,8,4,0,67,66,1,0,0,0,67,68,1,0,0,
        0,68,69,1,0,0,0,69,70,5,78,0,0,70,3,1,0,0,0,71,72,5,68,0,0,72,5,
        1,0,0,0,73,74,5,75,0,0,74,75,5,67,0,0,75,7,1,0,0,0,76,81,3,10,5,
        0,77,78,5,66,0,0,78,80,3,10,5,0,79,77,1,0,0,0,80,83,1,0,0,0,81,79,
        1,0,0,0,81,82,1,0,0,0,82,85,1,0,0,0,83,81,1,0,0,0,84,86,5,66,0,0,
        85,84,1,0,0,0,85,86,1,0,0,0,86,9,1,0,0,0,87,89,5,1,0,0,88,87,1,0,
        0,0,88,89,1,0,0,0,89,90,1,0,0,0,90,91,3,40,20,0,91,92,5,60,0,0,92,
        93,3,48,24,0,93,266,1,0,0,0,94,96,7,0,0,0,95,97,3,26,13,0,96,95,
        1,0,0,0,96,97,1,0,0,0,97,266,1,0,0,0,98,99,7,0,0,0,99,101,3,36,18,
        0,100,102,3,26,13,0,101,100,1,0,0,0,101,102,1,0,0,0,102,266,1,0,
        0,0,103,104,7,0,0,0,104,105,5,36,0,0,105,106,3,36,18,0,106,107,3,
        48,24,0,107,266,1,0,0,0,108,114,5,3,0,0,109,110,3,34,17,0,110,111,
        5,65,0,0,111,113,1,0,0,0,112,109,1,0,0,0,113,116,1,0,0,0,114,112,
        1,0,0,0,114,115,1,0,0,0,115,117,1,0,0,0,116,114,1,0,0,0,117,266,
        3,42,21,0,118,119,5,3,0,0,119,120,3,36,18,0,120,121,3,42,21,0,121,
        266,1,0,0,0,122,123,5,4,0,0,123,124,3,48,24,0,124,125,5,5,0,0,125,
        128,3,8,4,0,126,127,5,6,0,0,127,129,3,8,4,0,128,126,1,0,0,0,128,
        129,1,0,0,0,129,131,1,0,0,0,130,132,5,8,0,0,131,130,1,0,0,0,131,
        132,1,0,0,0,132,266,1,0,0,0,133,134,5,4,0,0,134,135,3,48,24,0,135,
        136,5,5,0,0,136,266,1,0,0,0,137,266,5,6,0,0,138,266,7,1,0,0,139,
        140,5,9,0,0,140,141,5,75,0,0,141,142,5,60,0,0,142,143,3,48,24,0,
        143,144,5,10,0,0,144,147,3,48,24,0,145,146,5,11,0,0,146,148,3,48,
        24,0,147,145,1,0,0,0,147,148,1,0,0,0,148,266,1,0,0,0,149,151,5,12,
        0,0,150,152,5,75,0,0,151,150,1,0,0,0,151,152,1,0,0,0,152,266,1,0,
        0,0,153,154,5,13,0,0,154,266,3,48,24,0,155,266,5,14,0,0,156,266,
        5,15,0,0,157,158,5,16,0,0,158,266,3,48,24,0,159,160,5,17,0,0,160,
        266,3,48,24,0,161,162,5,18,0,0,162,266,5,19,0,0,163,164,5,18,0,0,
        164,266,3,48,24,0,165,266,5,19,0,0,166,266,5,20,0,0,167,266,5,21,
        0,0,168,169,5,22,0,0,169,266,3,16,8,0,170,171,5,23,0,0,171,266,3,
        16,8,0,172,174,5,24,0,0,173,175,3,48,24,0,174,173,1,0,0,0,174,175,
        1,0,0,0,175,266,1,0,0,0,176,177,5,25,0,0,177,178,3,48,24,0,178,179,
        7,2,0,0,179,184,3,16,8,0,180,181,5,65,0,0,181,183,3,16,8,0,182,180,
        1,0,0,0,183,186,1,0,0,0,184,182,1,0,0,0,184,185,1,0,0,0,185,266,
        1,0,0,0,186,184,1,0,0,0,187,188,5,26,0,0,188,193,3,46,23,0,189,190,
        5,65,0,0,190,192,3,46,23,0,191,189,1,0,0,0,192,195,1,0,0,0,193,191,
        1,0,0,0,193,194,1,0,0,0,194,266,1,0,0,0,195,193,1,0,0,0,196,197,
        7,3,0,0,197,266,3,42,21,0,198,199,5,30,0,0,199,266,3,16,8,0,200,
        201,5,27,0,0,201,203,3,36,18,0,202,204,3,42,21,0,203,202,1,0,0,0,
        203,204,1,0,0,0,204,266,1,0,0,0,205,206,5,27,0,0,206,207,5,36,0,
        0,207,208,3,36,18,0,208,209,3,40,20,0,209,266,1,0,0,0,210,211,5,
        28,0,0,211,216,3,20,10,0,212,213,5,65,0,0,213,215,3,20,10,0,214,
        212,1,0,0,0,215,218,1,0,0,0,216,214,1,0,0,0,216,217,1,0,0,0,217,
        266,1,0,0,0,218,216,1,0,0,0,219,221,5,29,0,0,220,222,3,16,8,0,221,
        220,1,0,0,0,221,222,1,0,0,0,222,266,1,0,0,0,223,224,5,32,0,0,224,
        225,3,36,18,0,225,226,3,48,24,0,226,266,1,0,0,0,227,228,5,45,0,0,
        228,266,3,12,6,0,229,230,5,46,0,0,230,266,3,12,6,0,231,232,5,33,
        0,0,232,266,3,36,18,0,233,234,5,35,0,0,234,266,3,36,18,0,235,236,
        5,37,0,0,236,266,3,16,8,0,237,266,5,38,0,0,238,239,5,39,0,0,239,
        266,3,48,24,0,240,241,5,40,0,0,241,247,5,74,0,0,242,244,5,61,0,0,
        243,245,3,18,9,0,244,243,1,0,0,0,244,245,1,0,0,0,245,246,1,0,0,0,
        246,248,5,62,0,0,247,242,1,0,0,0,247,248,1,0,0,0,248,249,1,0,0,0,
        249,250,5,60,0,0,250,266,3,48,24,0,251,252,5,40,0,0,252,258,5,74,
        0,0,253,255,5,61,0,0,254,256,3,18,9,0,255,254,1,0,0,0,255,256,1,
        0,0,0,256,257,1,0,0,0,257,259,5,62,0,0,258,253,1,0,0,0,258,259,1,
        0,0,0,259,266,1,0,0,0,260,266,5,41,0,0,261,262,5,42,0,0,262,266,
        3,48,24,0,263,266,5,43,0,0,264,266,5,44,0,0,265,88,1,0,0,0,265,94,
        1,0,0,0,265,98,1,0,0,0,265,103,1,0,0,0,265,108,1,0,0,0,265,118,1,
        0,0,0,265,122,1,0,0,0,265,133,1,0,0,0,265,137,1,0,0,0,265,138,1,
        0,0,0,265,139,1,0,0,0,265,149,1,0,0,0,265,153,1,0,0,0,265,155,1,
        0,0,0,265,156,1,0,0,0,265,157,1,0,0,0,265,159,1,0,0,0,265,161,1,
        0,0,0,265,163,1,0,0,0,265,165,1,0,0,0,265,166,1,0,0,0,265,167,1,
        0,0,0,265,168,1,0,0,0,265,170,1,0,0,0,265,172,1,0,0,0,265,176,1,
        0,0,0,265,187,1,0,0,0,265,196,1,0,0,0,265,198,1,0,0,0,265,200,1,
        0,0,0,265,205,1,0,0,0,265,210,1,0,0,0,265,219,1,0,0,0,265,223,1,
        0,0,0,265,227,1,0,0,0,265,229,1,0,0,0,265,231,1,0,0,0,265,233,1,
        0,0,0,265,235,1,0,0,0,265,237,1,0,0,0,265,238,1,0,0,0,265,240,1,
        0,0,0,265,251,1,0,0,0,265,260,1,0,0,0,265,261,1,0,0,0,265,263,1,
        0,0,0,265,264,1,0,0,0,266,11,1,0,0,0,267,272,3,48,24,0,268,269,5,
        65,0,0,269,271,3,14,7,0,270,268,1,0,0,0,271,274,1,0,0,0,272,270,
        1,0,0,0,272,273,1,0,0,0,273,13,1,0,0,0,274,272,1,0,0,0,275,278,3,
        38,19,0,276,278,3,48,24,0,277,275,1,0,0,0,277,276,1,0,0,0,278,15,
        1,0,0,0,279,280,7,4,0,0,280,17,1,0,0,0,281,286,5,75,0,0,282,283,
        5,65,0,0,283,285,5,75,0,0,284,282,1,0,0,0,285,288,1,0,0,0,286,284,
        1,0,0,0,286,287,1,0,0,0,287,19,1,0,0,0,288,286,1,0,0,0,289,291,5,
        54,0,0,290,289,1,0,0,0,290,291,1,0,0,0,291,292,1,0,0,0,292,295,5,
        68,0,0,293,295,5,69,0,0,294,290,1,0,0,0,294,293,1,0,0,0,295,21,1,
        0,0,0,296,301,3,48,24,0,297,298,5,65,0,0,298,300,3,48,24,0,299,297,
        1,0,0,0,300,303,1,0,0,0,301,299,1,0,0,0,301,302,1,0,0,0,302,23,1,
        0,0,0,303,301,1,0,0,0,304,305,5,43,0,0,305,306,5,60,0,0,306,307,
        3,48,24,0,307,25,1,0,0,0,308,315,3,28,14,0,309,311,5,65,0,0,310,
        312,3,28,14,0,311,310,1,0,0,0,311,312,1,0,0,0,312,314,1,0,0,0,313,
        309,1,0,0,0,314,317,1,0,0,0,315,313,1,0,0,0,315,316,1,0,0,0,316,
        27,1,0,0,0,317,315,1,0,0,0,318,321,3,48,24,0,319,320,5,67,0,0,320,
        322,3,48,24,0,321,319,1,0,0,0,321,322,1,0,0,0,322,326,1,0,0,0,323,
        326,3,30,15,0,324,326,3,32,16,0,325,318,1,0,0,0,325,323,1,0,0,0,
        325,324,1,0,0,0,326,29,1,0,0,0,327,332,5,70,0,0,328,329,5,61,0,0,
        329,330,3,22,11,0,330,331,5,62,0,0,331,333,1,0,0,0,332,328,1,0,0,
        0,332,333,1,0,0,0,333,31,1,0,0,0,334,335,5,72,0,0,335,336,5,61,0,
        0,336,339,3,48,24,0,337,338,5,65,0,0,338,340,3,48,24,0,339,337,1,
        0,0,0,339,340,1,0,0,0,340,341,1,0,0,0,341,342,5,62,0,0,342,33,1,
        0,0,0,343,347,5,69,0,0,344,347,3,30,15,0,345,347,3,32,16,0,346,343,
        1,0,0,0,346,344,1,0,0,0,346,345,1,0,0,0,347,35,1,0,0,0,348,349,5,
        61,0,0,349,354,3,48,24,0,350,351,5,65,0,0,351,353,3,38,19,0,352,
        350,1,0,0,0,353,356,1,0,0,0,354,352,1,0,0,0,354,355,1,0,0,0,355,
        357,1,0,0,0,356,354,1,0,0,0,357,358,5,62,0,0,358,37,1,0,0,0,359,
        360,7,5,0,0,360,361,5,60,0,0,361,362,3,48,24,0,362,39,1,0,0,0,363,
        364,5,75,0,0,364,365,5,63,0,0,365,366,3,22,11,0,366,367,5,64,0,0,
        367,380,1,0,0,0,368,369,5,75,0,0,369,370,5,61,0,0,370,373,3,48,24,
        0,371,372,5,65,0,0,372,374,3,48,24,0,373,371,1,0,0,0,373,374,1,0,
        0,0,374,375,1,0,0,0,375,376,5,62,0,0,376,380,1,0,0,0,377,380,5,73,
        0,0,378,380,5,75,0,0,379,363,1,0,0,0,379,368,1,0,0,0,379,377,1,0,
        0,0,379,378,1,0,0,0,380,41,1,0,0,0,381,386,3,40,20,0,382,383,5,65,
        0,0,383,385,3,40,20,0,384,382,1,0,0,0,385,388,1,0,0,0,386,384,1,
        0,0,0,386,387,1,0,0,0,387,43,1,0,0,0,388,386,1,0,0,0,389,392,3,48,
        24,0,390,391,5,67,0,0,391,393,3,48,24,0,392,390,1,0,0,0,392,393,
        1,0,0,0,393,45,1,0,0,0,394,395,5,75,0,0,395,396,5,63,0,0,396,401,
        3,44,22,0,397,398,5,65,0,0,398,400,3,44,22,0,399,397,1,0,0,0,400,
        403,1,0,0,0,401,399,1,0,0,0,401,402,1,0,0,0,402,404,1,0,0,0,403,
        401,1,0,0,0,404,413,5,64,0,0,405,406,5,61,0,0,406,409,3,48,24,0,
        407,408,5,65,0,0,408,410,3,48,24,0,409,407,1,0,0,0,409,410,1,0,0,
        0,410,411,1,0,0,0,411,412,5,62,0,0,412,414,1,0,0,0,413,405,1,0,0,
        0,413,414,1,0,0,0,414,428,1,0,0,0,415,416,5,75,0,0,416,417,5,61,
        0,0,417,420,3,48,24,0,418,419,5,65,0,0,419,421,3,48,24,0,420,418,
        1,0,0,0,420,421,1,0,0,0,421,422,1,0,0,0,422,423,5,62,0,0,423,428,
        1,0,0,0,424,425,5,75,0,0,425,426,5,67,0,0,426,428,3,48,24,0,427,
        394,1,0,0,0,427,415,1,0,0,0,427,424,1,0,0,0,428,47,1,0,0,0,429,430,
        6,24,-1,0,430,431,7,6,0,0,431,434,3,48,24,7,432,434,3,50,25,0,433,
        429,1,0,0,0,433,432,1,0,0,0,434,452,1,0,0,0,435,436,10,6,0,0,436,
        437,5,49,0,0,437,451,3,48,24,7,438,439,10,5,0,0,439,440,7,7,0,0,
        440,451,3,48,24,6,441,442,10,4,0,0,442,443,7,8,0,0,443,451,3,48,
        24,5,444,445,10,3,0,0,445,446,7,9,0,0,446,451,3,48,24,4,447,448,
        10,2,0,0,448,449,7,10,0,0,449,451,3,48,24,3,450,435,1,0,0,0,450,
        438,1,0,0,0,450,441,1,0,0,0,450,444,1,0,0,0,450,447,1,0,0,0,451,
        454,1,0,0,0,452,450,1,0,0,0,452,453,1,0,0,0,453,49,1,0,0,0,454,452,
        1,0,0,0,455,495,5,68,0,0,456,495,5,69,0,0,457,495,5,71,0,0,458,459,
        5,75,0,0,459,460,5,61,0,0,460,461,3,48,24,0,461,462,5,67,0,0,462,
        463,3,48,24,0,463,464,5,62,0,0,464,495,1,0,0,0,465,471,5,74,0,0,
        466,468,5,61,0,0,467,469,3,22,11,0,468,467,1,0,0,0,468,469,1,0,0,
        0,469,470,1,0,0,0,470,472,5,62,0,0,471,466,1,0,0,0,471,472,1,0,0,
        0,472,495,1,0,0,0,473,474,7,11,0,0,474,476,5,61,0,0,475,477,3,22,
        11,0,476,475,1,0,0,0,476,477,1,0,0,0,477,480,1,0,0,0,478,479,5,65,
        0,0,479,481,3,24,12,0,480,478,1,0,0,0,480,481,1,0,0,0,481,482,1,
        0,0,0,482,495,5,62,0,0,483,484,5,75,0,0,484,485,5,63,0,0,485,486,
        3,22,11,0,486,487,5,64,0,0,487,495,1,0,0,0,488,495,5,73,0,0,489,
        495,5,75,0,0,490,491,5,61,0,0,491,492,3,48,24,0,492,493,5,62,0,0,
        493,495,1,0,0,0,494,455,1,0,0,0,494,456,1,0,0,0,494,457,1,0,0,0,
        494,458,1,0,0,0,494,465,1,0,0,0,494,473,1,0,0,0,494,483,1,0,0,0,
        494,488,1,0,0,0,494,489,1,0,0,0,494,490,1,0,0,0,495,51,1,0,0,0,56,
        55,61,64,67,81,85,88,96,101,114,128,131,147,151,174,184,193,203,
        216,221,244,247,255,258,265,272,277,286,290,294,301,311,315,321,
        325,332,339,346,354,373,379,386,392,401,409,413,420,427,433,450,
        452,468,471,476,480,494
    ]

class BBxParser ( Parser ):

    grammarFileName = "BBxParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'LET'", "<INVALID>", "'INPUT'", "'IF'", 
                     "'THEN'", "'ELSE'", "'ENDIF'", "'FI'", "'FOR'", "'TO'", 
                     "'STEP'", "'NEXT'", "'WHILE'", "'WEND'", "'REPEAT'", 
                     "'UNTIL'", "'SWITCH'", "'CASE'", "'DEFAULT'", "'BREAK'", 
                     "'SWEND'", "'GOTO'", "'GOSUB'", "'RETURN'", "'ON'", 
                     "'DIM'", "'READ'", "'DATA'", "'RESTORE'", "'EXITTO'", 
                     "'DREAD'", "'OPEN'", "'CLOSE'", "'WRITE'", "'REMOVE'", 
                     "'RECORD'", "'SETERR'", "'RETRY'", "'PRECISION'", "'DEF'", 
                     "'FNEND'", "'FNERR'", "'END'", "'STOP'", "'SERIAL'", 
                     "'MKEYED'", "'AND'", "'OR'", "'^'", "'!'", "'*'", "'/'", 
                     "'+'", "'-'", "'<='", "'>='", "'<>'", "'<'", "'>'", 
                     "'='", "'('", "')'", "'['", "']'", "','", "';'", "':'", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'@'" ]

    symbolicNames = [ "<INVALID>", "LET", "PRINT", "INPUT", "IF", "THEN", 
                      "ELSE", "ENDIF", "FI", "FOR", "TO", "STEP", "NEXT", 
                      "WHILE", "WEND", "REPEAT", "UNTIL", "SWITCH", "CASE", 
                      "DEFAULT", "BREAK", "SWEND", "GOTO", "GOSUB", "RETURN", 
                      "ON", "DIM", "READ", "DATA", "RESTORE", "EXITTO", 
                      "DREAD", "OPEN", "CLOSE", "WRITE", "REMOVE", "RECORD", 
                      "SETERR", "RETRY", "PRECISION", "DEF", "FNEND", "FNERR", 
                      "END", "STOP", "SERIAL", "MKEYED", "AND", "OR", "POW", 
                      "BANG", "STAR", "SLASH", "PLUS", "MINUS", "LE", "GE", 
                      "NE", "LT", "GT", "EQ", "LPAREN", "RPAREN", "LBRACK", 
                      "RBRACK", "COMMA", "SEMI", "COLON", "NUMBER", "STRING", 
                      "MNEMONIC", "HEXSTRING", "AT", "FIELDREF", "FNNAME", 
                      "IDENT", "CONTINUATION", "REMARK", "NEWLINE", "WS" ]

    RULE_program = 0
    RULE_line = 1
    RULE_lineNumber = 2
    RULE_label = 3
    RULE_statementList = 4
    RULE_statement = 5
    RULE_createArgs = 6
    RULE_createArg = 7
    RULE_target = 8
    RULE_paramList = 9
    RULE_dataItem = 10
    RULE_exprList = 11
    RULE_fnEnd = 12
    RULE_printList = 13
    RULE_printItem = 14
    RULE_mnemonic = 15
    RULE_atPos = 16
    RULE_inputPrompt = 17
    RULE_ioOpts = 18
    RULE_ioOpt = 19
    RULE_lvalue = 20
    RULE_lvalueList = 21
    RULE_dimRange = 22
    RULE_dimItem = 23
    RULE_expr = 24
    RULE_primary = 25

    ruleNames =  [ "program", "line", "lineNumber", "label", "statementList", 
                   "statement", "createArgs", "createArg", "target", "paramList", 
                   "dataItem", "exprList", "fnEnd", "printList", "printItem", 
                   "mnemonic", "atPos", "inputPrompt", "ioOpts", "ioOpt", 
                   "lvalue", "lvalueList", "dimRange", "dimItem", "expr", 
                   "primary" ]

    EOF = Token.EOF
    LET=1
    PRINT=2
    INPUT=3
    IF=4
    THEN=5
    ELSE=6
    ENDIF=7
    FI=8
    FOR=9
    TO=10
    STEP=11
    NEXT=12
    WHILE=13
    WEND=14
    REPEAT=15
    UNTIL=16
    SWITCH=17
    CASE=18
    DEFAULT=19
    BREAK=20
    SWEND=21
    GOTO=22
    GOSUB=23
    RETURN=24
    ON=25
    DIM=26
    READ=27
    DATA=28
    RESTORE=29
    EXITTO=30
    DREAD=31
    OPEN=32
    CLOSE=33
    WRITE=34
    REMOVE=35
    RECORD=36
    SETERR=37
    RETRY=38
    PRECISION=39
    DEF=40
    FNEND=41
    FNERR=42
    END=43
    STOP=44
    SERIAL=45
    MKEYED=46
    AND=47
    OR=48
    POW=49
    BANG=50
    STAR=51
    SLASH=52
    PLUS=53
    MINUS=54
    LE=55
    GE=56
    NE=57
    LT=58
    GT=59
    EQ=60
    LPAREN=61
    RPAREN=62
    LBRACK=63
    RBRACK=64
    COMMA=65
    SEMI=66
    COLON=67
    NUMBER=68
    STRING=69
    MNEMONIC=70
    HEXSTRING=71
    AT=72
    FIELDREF=73
    FNNAME=74
    IDENT=75
    CONTINUATION=76
    REMARK=77
    NEWLINE=78
    WS=79

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(BBxParser.EOF, 0)

        def line(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.LineContext)
            else:
                return self.getTypedRuleContext(BBxParser.LineContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = BBxParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 140668768875486) != 0) or ((((_la - 68)) & ~0x3f) == 0 and ((1 << (_la - 68)) & 1185) != 0):
                self.state = 52
                self.line()
                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 58
            self.match(BBxParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEWLINE(self):
            return self.getToken(BBxParser.NEWLINE, 0)

        def lineNumber(self):
            return self.getTypedRuleContext(BBxParser.LineNumberContext,0)


        def label(self):
            return self.getTypedRuleContext(BBxParser.LabelContext,0)


        def statementList(self):
            return self.getTypedRuleContext(BBxParser.StatementListContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_line

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLine" ):
                return visitor.visitLine(self)
            else:
                return visitor.visitChildren(self)




    def line(self):

        localctx = BBxParser.LineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_line)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==68:
                self.state = 60
                self.lineNumber()


            self.state = 64
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 63
                self.label()


            self.state = 67
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 140668768875486) != 0) or _la==73 or _la==75:
                self.state = 66
                self.statementList()


            self.state = 69
            self.match(BBxParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LineNumberContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_lineNumber

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLineNumber" ):
                return visitor.visitLineNumber(self)
            else:
                return visitor.visitChildren(self)




    def lineNumber(self):

        localctx = BBxParser.LineNumberContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_lineNumber)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.match(BBxParser.NUMBER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LabelContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_label

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLabel" ):
                return visitor.visitLabel(self)
            else:
                return visitor.visitChildren(self)




    def label(self):

        localctx = BBxParser.LabelContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_label)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self.match(BBxParser.IDENT)
            self.state = 74
            self.match(BBxParser.COLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.StatementContext)
            else:
                return self.getTypedRuleContext(BBxParser.StatementContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.SEMI)
            else:
                return self.getToken(BBxParser.SEMI, i)

        def getRuleIndex(self):
            return BBxParser.RULE_statementList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatementList" ):
                return visitor.visitStatementList(self)
            else:
                return visitor.visitChildren(self)




    def statementList(self):

        localctx = BBxParser.StatementListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_statementList)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 76
            self.statement()
            self.state = 81
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 77
                    self.match(BBxParser.SEMI)
                    self.state = 78
                    self.statement() 
                self.state = 83
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

            self.state = 85
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.state = 84
                self.match(BBxParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_statement

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class AssignStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def LET(self):
            return self.getToken(BBxParser.LET, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignStmt" ):
                return visitor.visitAssignStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrintStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintStmt" ):
                return visitor.visitPrintStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrintFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintFileStmt" ):
                return visitor.visitPrintFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class WriteRecordStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def RECORD(self):
            return self.getToken(BBxParser.RECORD, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def PRINT(self):
            return self.getToken(BBxParser.PRINT, 0)
        def WRITE(self):
            return self.getToken(BBxParser.WRITE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWriteRecordStmt" ):
                return visitor.visitWriteRecordStmt(self)
            else:
                return visitor.visitChildren(self)


    class InputStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INPUT(self):
            return self.getToken(BBxParser.INPUT, 0)
        def lvalueList(self):
            return self.getTypedRuleContext(BBxParser.LvalueListContext,0)

        def inputPrompt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.InputPromptContext)
            else:
                return self.getTypedRuleContext(BBxParser.InputPromptContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputStmt" ):
                return visitor.visitInputStmt(self)
            else:
                return visitor.visitChildren(self)


    class InputFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INPUT(self):
            return self.getToken(BBxParser.INPUT, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def lvalueList(self):
            return self.getTypedRuleContext(BBxParser.LvalueListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputFileStmt" ):
                return visitor.visitInputFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class IfInlineStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IF(self):
            return self.getToken(BBxParser.IF, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def THEN(self):
            return self.getToken(BBxParser.THEN, 0)
        def statementList(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.StatementListContext)
            else:
                return self.getTypedRuleContext(BBxParser.StatementListContext,i)

        def ELSE(self):
            return self.getToken(BBxParser.ELSE, 0)
        def FI(self):
            return self.getToken(BBxParser.FI, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfInlineStmt" ):
                return visitor.visitIfInlineStmt(self)
            else:
                return visitor.visitChildren(self)


    class IfBlockStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IF(self):
            return self.getToken(BBxParser.IF, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def THEN(self):
            return self.getToken(BBxParser.THEN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfBlockStmt" ):
                return visitor.visitIfBlockStmt(self)
            else:
                return visitor.visitChildren(self)


    class ElseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ELSE(self):
            return self.getToken(BBxParser.ELSE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseStmt" ):
                return visitor.visitElseStmt(self)
            else:
                return visitor.visitChildren(self)


    class EndifStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ENDIF(self):
            return self.getToken(BBxParser.ENDIF, 0)
        def FI(self):
            return self.getToken(BBxParser.FI, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEndifStmt" ):
                return visitor.visitEndifStmt(self)
            else:
                return visitor.visitChildren(self)


    class ForStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FOR(self):
            return self.getToken(BBxParser.FOR, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def TO(self):
            return self.getToken(BBxParser.TO, 0)
        def STEP(self):
            return self.getToken(BBxParser.STEP, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)


    class NextStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NEXT(self):
            return self.getToken(BBxParser.NEXT, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNextStmt" ):
                return visitor.visitNextStmt(self)
            else:
                return visitor.visitChildren(self)


    class WhileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def WHILE(self):
            return self.getToken(BBxParser.WHILE, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStmt" ):
                return visitor.visitWhileStmt(self)
            else:
                return visitor.visitChildren(self)


    class WendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def WEND(self):
            return self.getToken(BBxParser.WEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWendStmt" ):
                return visitor.visitWendStmt(self)
            else:
                return visitor.visitChildren(self)


    class RepeatStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def REPEAT(self):
            return self.getToken(BBxParser.REPEAT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRepeatStmt" ):
                return visitor.visitRepeatStmt(self)
            else:
                return visitor.visitChildren(self)


    class UntilStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def UNTIL(self):
            return self.getToken(BBxParser.UNTIL, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUntilStmt" ):
                return visitor.visitUntilStmt(self)
            else:
                return visitor.visitChildren(self)


    class SwitchStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SWITCH(self):
            return self.getToken(BBxParser.SWITCH, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwitchStmt" ):
                return visitor.visitSwitchStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefaultStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CASE(self):
            return self.getToken(BBxParser.CASE, 0)
        def DEFAULT(self):
            return self.getToken(BBxParser.DEFAULT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefaultStmt" ):
                return visitor.visitDefaultStmt(self)
            else:
                return visitor.visitChildren(self)


    class CaseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CASE(self):
            return self.getToken(BBxParser.CASE, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCaseStmt" ):
                return visitor.visitCaseStmt(self)
            else:
                return visitor.visitChildren(self)


    class BreakStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def BREAK(self):
            return self.getToken(BBxParser.BREAK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakStmt" ):
                return visitor.visitBreakStmt(self)
            else:
                return visitor.visitChildren(self)


    class SwendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SWEND(self):
            return self.getToken(BBxParser.SWEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwendStmt" ):
                return visitor.visitSwendStmt(self)
            else:
                return visitor.visitChildren(self)


    class GotoStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GOTO(self):
            return self.getToken(BBxParser.GOTO, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGotoStmt" ):
                return visitor.visitGotoStmt(self)
            else:
                return visitor.visitChildren(self)


    class GosubStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def GOSUB(self):
            return self.getToken(BBxParser.GOSUB, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGosubStmt" ):
                return visitor.visitGosubStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReturnStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RETURN(self):
            return self.getToken(BBxParser.RETURN, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStmt" ):
                return visitor.visitReturnStmt(self)
            else:
                return visitor.visitChildren(self)


    class OnStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ON(self):
            return self.getToken(BBxParser.ON, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def target(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.TargetContext)
            else:
                return self.getTypedRuleContext(BBxParser.TargetContext,i)

        def GOTO(self):
            return self.getToken(BBxParser.GOTO, 0)
        def GOSUB(self):
            return self.getToken(BBxParser.GOSUB, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOnStmt" ):
                return visitor.visitOnStmt(self)
            else:
                return visitor.visitChildren(self)


    class DimStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DIM(self):
            return self.getToken(BBxParser.DIM, 0)
        def dimItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DimItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.DimItemContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimStmt" ):
                return visitor.visitDimStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadDataStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def lvalueList(self):
            return self.getTypedRuleContext(BBxParser.LvalueListContext,0)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def DREAD(self):
            return self.getToken(BBxParser.DREAD, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadDataStmt" ):
                return visitor.visitReadDataStmt(self)
            else:
                return visitor.visitChildren(self)


    class ExittoStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EXITTO(self):
            return self.getToken(BBxParser.EXITTO, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExittoStmt" ):
                return visitor.visitExittoStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadFileStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def lvalueList(self):
            return self.getTypedRuleContext(BBxParser.LvalueListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadFileStmt" ):
                return visitor.visitReadFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReadRecordStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def RECORD(self):
            return self.getToken(BBxParser.RECORD, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadRecordStmt" ):
                return visitor.visitReadRecordStmt(self)
            else:
                return visitor.visitChildren(self)


    class DataStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DATA(self):
            return self.getToken(BBxParser.DATA, 0)
        def dataItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DataItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.DataItemContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataStmt" ):
                return visitor.visitDataStmt(self)
            else:
                return visitor.visitChildren(self)


    class RestoreStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RESTORE(self):
            return self.getToken(BBxParser.RESTORE, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRestoreStmt" ):
                return visitor.visitRestoreStmt(self)
            else:
                return visitor.visitChildren(self)


    class OpenStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def OPEN(self):
            return self.getToken(BBxParser.OPEN, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOpenStmt" ):
                return visitor.visitOpenStmt(self)
            else:
                return visitor.visitChildren(self)


    class SerialStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SERIAL(self):
            return self.getToken(BBxParser.SERIAL, 0)
        def createArgs(self):
            return self.getTypedRuleContext(BBxParser.CreateArgsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSerialStmt" ):
                return visitor.visitSerialStmt(self)
            else:
                return visitor.visitChildren(self)


    class MkeyedStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def MKEYED(self):
            return self.getToken(BBxParser.MKEYED, 0)
        def createArgs(self):
            return self.getTypedRuleContext(BBxParser.CreateArgsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMkeyedStmt" ):
                return visitor.visitMkeyedStmt(self)
            else:
                return visitor.visitChildren(self)


    class CloseStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CLOSE(self):
            return self.getToken(BBxParser.CLOSE, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCloseStmt" ):
                return visitor.visitCloseStmt(self)
            else:
                return visitor.visitChildren(self)


    class RemoveStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def REMOVE(self):
            return self.getToken(BBxParser.REMOVE, 0)
        def ioOpts(self):
            return self.getTypedRuleContext(BBxParser.IoOptsContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRemoveStmt" ):
                return visitor.visitRemoveStmt(self)
            else:
                return visitor.visitChildren(self)


    class SeterrStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SETERR(self):
            return self.getToken(BBxParser.SETERR, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeterrStmt" ):
                return visitor.visitSeterrStmt(self)
            else:
                return visitor.visitChildren(self)


    class RetryStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def RETRY(self):
            return self.getToken(BBxParser.RETRY, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetryStmt" ):
                return visitor.visitRetryStmt(self)
            else:
                return visitor.visitChildren(self)


    class PrecisionStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def PRECISION(self):
            return self.getToken(BBxParser.PRECISION, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrecisionStmt" ):
                return visitor.visitPrecisionStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefInlineStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DEF(self):
            return self.getToken(BBxParser.DEF, 0)
        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def paramList(self):
            return self.getTypedRuleContext(BBxParser.ParamListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefInlineStmt" ):
                return visitor.visitDefInlineStmt(self)
            else:
                return visitor.visitChildren(self)


    class DefBlockStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DEF(self):
            return self.getToken(BBxParser.DEF, 0)
        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def paramList(self):
            return self.getTypedRuleContext(BBxParser.ParamListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefBlockStmt" ):
                return visitor.visitDefBlockStmt(self)
            else:
                return visitor.visitChildren(self)


    class FnendStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNEND(self):
            return self.getToken(BBxParser.FNEND, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnendStmt" ):
                return visitor.visitFnendStmt(self)
            else:
                return visitor.visitChildren(self)


    class FnerrStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNERR(self):
            return self.getToken(BBxParser.FNERR, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnerrStmt" ):
                return visitor.visitFnerrStmt(self)
            else:
                return visitor.visitChildren(self)


    class EndStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEndStmt" ):
                return visitor.visitEndStmt(self)
            else:
                return visitor.visitChildren(self)


    class StopStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STOP(self):
            return self.getToken(BBxParser.STOP, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStopStmt" ):
                return visitor.visitStopStmt(self)
            else:
                return visitor.visitChildren(self)



    def statement(self):

        localctx = BBxParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_statement)
        self._la = 0 # Token type
        try:
            self.state = 265
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                localctx = BBxParser.AssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 88
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==1:
                    self.state = 87
                    self.match(BBxParser.LET)


                self.state = 90
                self.lvalue()
                self.state = 91
                self.match(BBxParser.EQ)
                self.state = 92
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BBxParser.PrintStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 94
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==34):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 96
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 534790345) != 0):
                    self.state = 95
                    self.printList()


                pass

            elif la_ == 3:
                localctx = BBxParser.PrintFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 98
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==34):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 99
                self.ioOpts()
                self.state = 101
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 534790345) != 0):
                    self.state = 100
                    self.printList()


                pass

            elif la_ == 4:
                localctx = BBxParser.WriteRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 103
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==34):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 104
                self.match(BBxParser.RECORD)
                self.state = 105
                self.ioOpts()
                self.state = 106
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BBxParser.InputStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 108
                self.match(BBxParser.INPUT)
                self.state = 114
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while ((((_la - 69)) & ~0x3f) == 0 and ((1 << (_la - 69)) & 11) != 0):
                    self.state = 109
                    self.inputPrompt()
                    self.state = 110
                    self.match(BBxParser.COMMA)
                    self.state = 116
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 117
                self.lvalueList()
                pass

            elif la_ == 6:
                localctx = BBxParser.InputFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 118
                self.match(BBxParser.INPUT)
                self.state = 119
                self.ioOpts()
                self.state = 120
                self.lvalueList()
                pass

            elif la_ == 7:
                localctx = BBxParser.IfInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 122
                self.match(BBxParser.IF)
                self.state = 123
                self.expr(0)
                self.state = 124
                self.match(BBxParser.THEN)
                self.state = 125
                self.statementList()
                self.state = 128
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 126
                    self.match(BBxParser.ELSE)
                    self.state = 127
                    self.statementList()


                self.state = 131
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
                if la_ == 1:
                    self.state = 130
                    self.match(BBxParser.FI)


                pass

            elif la_ == 8:
                localctx = BBxParser.IfBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 133
                self.match(BBxParser.IF)
                self.state = 134
                self.expr(0)
                self.state = 135
                self.match(BBxParser.THEN)
                pass

            elif la_ == 9:
                localctx = BBxParser.ElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 137
                self.match(BBxParser.ELSE)
                pass

            elif la_ == 10:
                localctx = BBxParser.EndifStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 138
                _la = self._input.LA(1)
                if not(_la==7 or _la==8):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 11:
                localctx = BBxParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 139
                self.match(BBxParser.FOR)
                self.state = 140
                self.match(BBxParser.IDENT)
                self.state = 141
                self.match(BBxParser.EQ)
                self.state = 142
                self.expr(0)
                self.state = 143
                self.match(BBxParser.TO)
                self.state = 144
                self.expr(0)
                self.state = 147
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==11:
                    self.state = 145
                    self.match(BBxParser.STEP)
                    self.state = 146
                    self.expr(0)


                pass

            elif la_ == 12:
                localctx = BBxParser.NextStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 149
                self.match(BBxParser.NEXT)
                self.state = 151
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==75:
                    self.state = 150
                    self.match(BBxParser.IDENT)


                pass

            elif la_ == 13:
                localctx = BBxParser.WhileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 153
                self.match(BBxParser.WHILE)
                self.state = 154
                self.expr(0)
                pass

            elif la_ == 14:
                localctx = BBxParser.WendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 155
                self.match(BBxParser.WEND)
                pass

            elif la_ == 15:
                localctx = BBxParser.RepeatStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 15)
                self.state = 156
                self.match(BBxParser.REPEAT)
                pass

            elif la_ == 16:
                localctx = BBxParser.UntilStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 16)
                self.state = 157
                self.match(BBxParser.UNTIL)
                self.state = 158
                self.expr(0)
                pass

            elif la_ == 17:
                localctx = BBxParser.SwitchStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 17)
                self.state = 159
                self.match(BBxParser.SWITCH)
                self.state = 160
                self.expr(0)
                pass

            elif la_ == 18:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 18)
                self.state = 161
                self.match(BBxParser.CASE)
                self.state = 162
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 19:
                localctx = BBxParser.CaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 19)
                self.state = 163
                self.match(BBxParser.CASE)
                self.state = 164
                self.expr(0)
                pass

            elif la_ == 20:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 20)
                self.state = 165
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 21:
                localctx = BBxParser.BreakStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 21)
                self.state = 166
                self.match(BBxParser.BREAK)
                pass

            elif la_ == 22:
                localctx = BBxParser.SwendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 22)
                self.state = 167
                self.match(BBxParser.SWEND)
                pass

            elif la_ == 23:
                localctx = BBxParser.GotoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 23)
                self.state = 168
                self.match(BBxParser.GOTO)
                self.state = 169
                self.target()
                pass

            elif la_ == 24:
                localctx = BBxParser.GosubStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 24)
                self.state = 170
                self.match(BBxParser.GOSUB)
                self.state = 171
                self.target()
                pass

            elif la_ == 25:
                localctx = BBxParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 25)
                self.state = 172
                self.match(BBxParser.RETURN)
                self.state = 174
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 492847305) != 0):
                    self.state = 173
                    self.expr(0)


                pass

            elif la_ == 26:
                localctx = BBxParser.OnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 26)
                self.state = 176
                self.match(BBxParser.ON)
                self.state = 177
                self.expr(0)
                self.state = 178
                _la = self._input.LA(1)
                if not(_la==22 or _la==23):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 179
                self.target()
                self.state = 184
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==65:
                    self.state = 180
                    self.match(BBxParser.COMMA)
                    self.state = 181
                    self.target()
                    self.state = 186
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 27:
                localctx = BBxParser.DimStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 27)
                self.state = 187
                self.match(BBxParser.DIM)
                self.state = 188
                self.dimItem()
                self.state = 193
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==65:
                    self.state = 189
                    self.match(BBxParser.COMMA)
                    self.state = 190
                    self.dimItem()
                    self.state = 195
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 28:
                localctx = BBxParser.ReadDataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 28)
                self.state = 196
                _la = self._input.LA(1)
                if not(_la==27 or _la==31):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 197
                self.lvalueList()
                pass

            elif la_ == 29:
                localctx = BBxParser.ExittoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 29)
                self.state = 198
                self.match(BBxParser.EXITTO)
                self.state = 199
                self.target()
                pass

            elif la_ == 30:
                localctx = BBxParser.ReadFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 30)
                self.state = 200
                self.match(BBxParser.READ)
                self.state = 201
                self.ioOpts()
                self.state = 203
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==73 or _la==75:
                    self.state = 202
                    self.lvalueList()


                pass

            elif la_ == 31:
                localctx = BBxParser.ReadRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 31)
                self.state = 205
                self.match(BBxParser.READ)
                self.state = 206
                self.match(BBxParser.RECORD)
                self.state = 207
                self.ioOpts()
                self.state = 208
                self.lvalue()
                pass

            elif la_ == 32:
                localctx = BBxParser.DataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 32)
                self.state = 210
                self.match(BBxParser.DATA)
                self.state = 211
                self.dataItem()
                self.state = 216
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==65:
                    self.state = 212
                    self.match(BBxParser.COMMA)
                    self.state = 213
                    self.dataItem()
                    self.state = 218
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 33:
                localctx = BBxParser.RestoreStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 33)
                self.state = 219
                self.match(BBxParser.RESTORE)
                self.state = 221
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==68 or _la==75:
                    self.state = 220
                    self.target()


                pass

            elif la_ == 34:
                localctx = BBxParser.OpenStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 34)
                self.state = 223
                self.match(BBxParser.OPEN)
                self.state = 224
                self.ioOpts()
                self.state = 225
                self.expr(0)
                pass

            elif la_ == 35:
                localctx = BBxParser.SerialStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 35)
                self.state = 227
                self.match(BBxParser.SERIAL)
                self.state = 228
                self.createArgs()
                pass

            elif la_ == 36:
                localctx = BBxParser.MkeyedStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 36)
                self.state = 229
                self.match(BBxParser.MKEYED)
                self.state = 230
                self.createArgs()
                pass

            elif la_ == 37:
                localctx = BBxParser.CloseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 37)
                self.state = 231
                self.match(BBxParser.CLOSE)
                self.state = 232
                self.ioOpts()
                pass

            elif la_ == 38:
                localctx = BBxParser.RemoveStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 38)
                self.state = 233
                self.match(BBxParser.REMOVE)
                self.state = 234
                self.ioOpts()
                pass

            elif la_ == 39:
                localctx = BBxParser.SeterrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 39)
                self.state = 235
                self.match(BBxParser.SETERR)
                self.state = 236
                self.target()
                pass

            elif la_ == 40:
                localctx = BBxParser.RetryStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 40)
                self.state = 237
                self.match(BBxParser.RETRY)
                pass

            elif la_ == 41:
                localctx = BBxParser.PrecisionStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 41)
                self.state = 238
                self.match(BBxParser.PRECISION)
                self.state = 239
                self.expr(0)
                pass

            elif la_ == 42:
                localctx = BBxParser.DefInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 42)
                self.state = 240
                self.match(BBxParser.DEF)
                self.state = 241
                self.match(BBxParser.FNNAME)
                self.state = 247
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==61:
                    self.state = 242
                    self.match(BBxParser.LPAREN)
                    self.state = 244
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==75:
                        self.state = 243
                        self.paramList()


                    self.state = 246
                    self.match(BBxParser.RPAREN)


                self.state = 249
                self.match(BBxParser.EQ)
                self.state = 250
                self.expr(0)
                pass

            elif la_ == 43:
                localctx = BBxParser.DefBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 43)
                self.state = 251
                self.match(BBxParser.DEF)
                self.state = 252
                self.match(BBxParser.FNNAME)
                self.state = 258
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==61:
                    self.state = 253
                    self.match(BBxParser.LPAREN)
                    self.state = 255
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==75:
                        self.state = 254
                        self.paramList()


                    self.state = 257
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 44:
                localctx = BBxParser.FnendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 44)
                self.state = 260
                self.match(BBxParser.FNEND)
                pass

            elif la_ == 45:
                localctx = BBxParser.FnerrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 45)
                self.state = 261
                self.match(BBxParser.FNERR)
                self.state = 262
                self.expr(0)
                pass

            elif la_ == 46:
                localctx = BBxParser.EndStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 46)
                self.state = 263
                self.match(BBxParser.END)
                pass

            elif la_ == 47:
                localctx = BBxParser.StopStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 47)
                self.state = 264
                self.match(BBxParser.STOP)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CreateArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def createArg(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.CreateArgContext)
            else:
                return self.getTypedRuleContext(BBxParser.CreateArgContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_createArgs

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCreateArgs" ):
                return visitor.visitCreateArgs(self)
            else:
                return visitor.visitChildren(self)




    def createArgs(self):

        localctx = BBxParser.CreateArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_createArgs)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 267
            self.expr(0)
            self.state = 272
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==65:
                self.state = 268
                self.match(BBxParser.COMMA)
                self.state = 269
                self.createArg()
                self.state = 274
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CreateArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ioOpt(self):
            return self.getTypedRuleContext(BBxParser.IoOptContext,0)


        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_createArg

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCreateArg" ):
                return visitor.visitCreateArg(self)
            else:
                return visitor.visitChildren(self)




    def createArg(self):

        localctx = BBxParser.CreateArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_createArg)
        try:
            self.state = 277
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,26,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 275
                self.ioOpt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 276
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TargetContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_target

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTarget" ):
                return visitor.visitTarget(self)
            else:
                return visitor.visitChildren(self)




    def target(self):

        localctx = BBxParser.TargetContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_target)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 279
            _la = self._input.LA(1)
            if not(_la==68 or _la==75):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.IDENT)
            else:
                return self.getToken(BBxParser.IDENT, i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_paramList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamList" ):
                return visitor.visitParamList(self)
            else:
                return visitor.visitChildren(self)




    def paramList(self):

        localctx = BBxParser.ParamListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_paramList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 281
            self.match(BBxParser.IDENT)
            self.state = 286
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==65:
                self.state = 282
                self.match(BBxParser.COMMA)
                self.state = 283
                self.match(BBxParser.IDENT)
                self.state = 288
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_dataItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDataItem" ):
                return visitor.visitDataItem(self)
            else:
                return visitor.visitChildren(self)




    def dataItem(self):

        localctx = BBxParser.DataItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_dataItem)
        self._la = 0 # Token type
        try:
            self.state = 294
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [54, 68]:
                self.enterOuterAlt(localctx, 1)
                self.state = 290
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==54:
                    self.state = 289
                    self.match(BBxParser.MINUS)


                self.state = 292
                self.match(BBxParser.NUMBER)
                pass
            elif token in [69]:
                self.enterOuterAlt(localctx, 2)
                self.state = 293
                self.match(BBxParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_exprList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprList" ):
                return visitor.visitExprList(self)
            else:
                return visitor.visitChildren(self)




    def exprList(self):

        localctx = BBxParser.ExprListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_exprList)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 296
            self.expr(0)
            self.state = 301
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,30,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 297
                    self.match(BBxParser.COMMA)
                    self.state = 298
                    self.expr(0) 
                self.state = 303
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FnEndContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_fnEnd

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFnEnd" ):
                return visitor.visitFnEnd(self)
            else:
                return visitor.visitChildren(self)




    def fnEnd(self):

        localctx = BBxParser.FnEndContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_fnEnd)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 304
            self.match(BBxParser.END)
            self.state = 305
            self.match(BBxParser.EQ)
            self.state = 306
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def printItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.PrintItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.PrintItemContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_printList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintList" ):
                return visitor.visitPrintList(self)
            else:
                return visitor.visitChildren(self)




    def printList(self):

        localctx = BBxParser.PrintListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_printList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 308
            self.printItem()
            self.state = 315
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==65:
                self.state = 309
                self.match(BBxParser.COMMA)
                self.state = 311
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 534790345) != 0):
                    self.state = 310
                    self.printItem()


                self.state = 317
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def mnemonic(self):
            return self.getTypedRuleContext(BBxParser.MnemonicContext,0)


        def atPos(self):
            return self.getTypedRuleContext(BBxParser.AtPosContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_printItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintItem" ):
                return visitor.visitPrintItem(self)
            else:
                return visitor.visitChildren(self)




    def printItem(self):

        localctx = BBxParser.PrintItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_printItem)
        self._la = 0 # Token type
        try:
            self.state = 325
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [47, 50, 53, 54, 61, 68, 69, 71, 73, 74, 75]:
                self.enterOuterAlt(localctx, 1)
                self.state = 318
                self.expr(0)
                self.state = 321
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==67:
                    self.state = 319
                    self.match(BBxParser.COLON)
                    self.state = 320
                    self.expr(0)


                pass
            elif token in [70]:
                self.enterOuterAlt(localctx, 2)
                self.state = 323
                self.mnemonic()
                pass
            elif token in [72]:
                self.enterOuterAlt(localctx, 3)
                self.state = 324
                self.atPos()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MnemonicContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MNEMONIC(self):
            return self.getToken(BBxParser.MNEMONIC, 0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_mnemonic

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMnemonic" ):
                return visitor.visitMnemonic(self)
            else:
                return visitor.visitChildren(self)




    def mnemonic(self):

        localctx = BBxParser.MnemonicContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_mnemonic)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 327
            self.match(BBxParser.MNEMONIC)
            self.state = 332
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==61:
                self.state = 328
                self.match(BBxParser.LPAREN)
                self.state = 329
                self.exprList()
                self.state = 330
                self.match(BBxParser.RPAREN)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtPosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def AT(self):
            return self.getToken(BBxParser.AT, 0)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_atPos

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtPos" ):
                return visitor.visitAtPos(self)
            else:
                return visitor.visitChildren(self)




    def atPos(self):

        localctx = BBxParser.AtPosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_atPos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 334
            self.match(BBxParser.AT)
            self.state = 335
            self.match(BBxParser.LPAREN)
            self.state = 336
            self.expr(0)
            self.state = 339
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==65:
                self.state = 337
                self.match(BBxParser.COMMA)
                self.state = 338
                self.expr(0)


            self.state = 341
            self.match(BBxParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InputPromptContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def mnemonic(self):
            return self.getTypedRuleContext(BBxParser.MnemonicContext,0)


        def atPos(self):
            return self.getTypedRuleContext(BBxParser.AtPosContext,0)


        def getRuleIndex(self):
            return BBxParser.RULE_inputPrompt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputPrompt" ):
                return visitor.visitInputPrompt(self)
            else:
                return visitor.visitChildren(self)




    def inputPrompt(self):

        localctx = BBxParser.InputPromptContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_inputPrompt)
        try:
            self.state = 346
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [69]:
                self.enterOuterAlt(localctx, 1)
                self.state = 343
                self.match(BBxParser.STRING)
                pass
            elif token in [70]:
                self.enterOuterAlt(localctx, 2)
                self.state = 344
                self.mnemonic()
                pass
            elif token in [72]:
                self.enterOuterAlt(localctx, 3)
                self.state = 345
                self.atPos()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IoOptsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def ioOpt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.IoOptContext)
            else:
                return self.getTypedRuleContext(BBxParser.IoOptContext,i)


        def getRuleIndex(self):
            return BBxParser.RULE_ioOpts

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIoOpts" ):
                return visitor.visitIoOpts(self)
            else:
                return visitor.visitChildren(self)




    def ioOpts(self):

        localctx = BBxParser.IoOptsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_ioOpts)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 348
            self.match(BBxParser.LPAREN)
            self.state = 349
            self.expr(0)
            self.state = 354
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==65:
                self.state = 350
                self.match(BBxParser.COMMA)
                self.state = 351
                self.ioOpt()
                self.state = 356
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 357
            self.match(BBxParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IoOptContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def END(self):
            return self.getToken(BBxParser.END, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_ioOpt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIoOpt" ):
                return visitor.visitIoOpt(self)
            else:
                return visitor.visitChildren(self)




    def ioOpt(self):

        localctx = BBxParser.IoOptContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_ioOpt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 359
            _la = self._input.LA(1)
            if not(_la==43 or _la==75):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 360
            self.match(BBxParser.EQ)
            self.state = 361
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_lvalue

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ArrayLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayLvalue" ):
                return visitor.visitArrayLvalue(self)
            else:
                return visitor.visitChildren(self)


    class SubstrLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubstrLvalue" ):
                return visitor.visitSubstrLvalue(self)
            else:
                return visitor.visitChildren(self)


    class FieldLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FIELDREF(self):
            return self.getToken(BBxParser.FIELDREF, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldLvalue" ):
                return visitor.visitFieldLvalue(self)
            else:
                return visitor.visitChildren(self)


    class VarLvalueContext(LvalueContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.LvalueContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarLvalue" ):
                return visitor.visitVarLvalue(self)
            else:
                return visitor.visitChildren(self)



    def lvalue(self):

        localctx = BBxParser.LvalueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_lvalue)
        self._la = 0 # Token type
        try:
            self.state = 379
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                localctx = BBxParser.ArrayLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 363
                self.match(BBxParser.IDENT)
                self.state = 364
                self.match(BBxParser.LBRACK)
                self.state = 365
                self.exprList()
                self.state = 366
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.SubstrLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 368
                self.match(BBxParser.IDENT)
                self.state = 369
                self.match(BBxParser.LPAREN)
                self.state = 370
                self.expr(0)
                self.state = 373
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 371
                    self.match(BBxParser.COMMA)
                    self.state = 372
                    self.expr(0)


                self.state = 375
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.FieldLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 377
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 4:
                localctx = BBxParser.VarLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 378
                self.match(BBxParser.IDENT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalueListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lvalue(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.LvalueContext)
            else:
                return self.getTypedRuleContext(BBxParser.LvalueContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_lvalueList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLvalueList" ):
                return visitor.visitLvalueList(self)
            else:
                return visitor.visitChildren(self)




    def lvalueList(self):

        localctx = BBxParser.LvalueListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 381
            self.lvalue()
            self.state = 386
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==65:
                self.state = 382
                self.match(BBxParser.COMMA)
                self.state = 383
                self.lvalue()
                self.state = 388
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DimRangeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)


        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_dimRange

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimRange" ):
                return visitor.visitDimRange(self)
            else:
                return visitor.visitChildren(self)




    def dimRange(self):

        localctx = BBxParser.DimRangeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_dimRange)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 389
            self.expr(0)
            self.state = 392
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==67:
                self.state = 390
                self.match(BBxParser.COLON)
                self.state = 391
                self.expr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DimItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_dimItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class DimArrayContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def dimRange(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.DimRangeContext)
            else:
                return self.getTypedRuleContext(BBxParser.DimRangeContext,i)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimArray" ):
                return visitor.visitDimArray(self)
            else:
                return visitor.visitChildren(self)


    class DimStringContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimString" ):
                return visitor.visitDimString(self)
            else:
                return visitor.visitChildren(self)


    class DimTemplateContext(DimItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.DimItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDimTemplate" ):
                return visitor.visitDimTemplate(self)
            else:
                return visitor.visitChildren(self)



    def dimItem(self):

        localctx = BBxParser.DimItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_dimItem)
        self._la = 0 # Token type
        try:
            self.state = 427
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,47,self._ctx)
            if la_ == 1:
                localctx = BBxParser.DimArrayContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 394
                self.match(BBxParser.IDENT)
                self.state = 395
                self.match(BBxParser.LBRACK)
                self.state = 396
                self.dimRange()
                self.state = 401
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==65:
                    self.state = 397
                    self.match(BBxParser.COMMA)
                    self.state = 398
                    self.dimRange()
                    self.state = 403
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 404
                self.match(BBxParser.RBRACK)
                self.state = 413
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==61:
                    self.state = 405
                    self.match(BBxParser.LPAREN)
                    self.state = 406
                    self.expr(0)
                    self.state = 409
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==65:
                        self.state = 407
                        self.match(BBxParser.COMMA)
                        self.state = 408
                        self.expr(0)


                    self.state = 411
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.DimStringContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 415
                self.match(BBxParser.IDENT)
                self.state = 416
                self.match(BBxParser.LPAREN)
                self.state = 417
                self.expr(0)
                self.state = 420
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 418
                    self.match(BBxParser.COMMA)
                    self.state = 419
                    self.expr(0)


                self.state = 422
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.DimTemplateContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 424
                self.match(BBxParser.IDENT)
                self.state = 425
                self.match(BBxParser.COLON)
                self.state = 426
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class UnaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def PLUS(self):
            return self.getToken(BBxParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)
        def BANG(self):
            return self.getToken(BBxParser.BANG, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpr" ):
                return visitor.visitUnaryExpr(self)
            else:
                return visitor.visitChildren(self)


    class PrimaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def primary(self):
            return self.getTypedRuleContext(BBxParser.PrimaryContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaryExpr" ):
                return visitor.visitPrimaryExpr(self)
            else:
                return visitor.visitChildren(self)


    class PowExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def POW(self):
            return self.getToken(BBxParser.POW, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPowExpr" ):
                return visitor.visitPowExpr(self)
            else:
                return visitor.visitChildren(self)


    class MulExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)
        def SLASH(self):
            return self.getToken(BBxParser.SLASH, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulExpr" ):
                return visitor.visitMulExpr(self)
            else:
                return visitor.visitChildren(self)


    class AddExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def PLUS(self):
            return self.getToken(BBxParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(BBxParser.MINUS, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddExpr" ):
                return visitor.visitAddExpr(self)
            else:
                return visitor.visitChildren(self)


    class CmpExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def LT(self):
            return self.getToken(BBxParser.LT, 0)
        def LE(self):
            return self.getToken(BBxParser.LE, 0)
        def GT(self):
            return self.getToken(BBxParser.GT, 0)
        def GE(self):
            return self.getToken(BBxParser.GE, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def NE(self):
            return self.getToken(BBxParser.NE, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCmpExpr" ):
                return visitor.visitCmpExpr(self)
            else:
                return visitor.visitChildren(self)


    class LogicExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def AND(self):
            return self.getToken(BBxParser.AND, 0)
        def OR(self):
            return self.getToken(BBxParser.OR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicExpr" ):
                return visitor.visitLogicExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = BBxParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 48
        self.enterRecursionRule(localctx, 48, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 433
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [50, 53, 54]:
                localctx = BBxParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 430
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 28147497671065600) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 431
                self.expr(7)
                pass
            elif token in [47, 61, 68, 69, 71, 73, 74, 75]:
                localctx = BBxParser.PrimaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 432
                self.primary()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 452
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,50,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 450
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,49,self._ctx)
                    if la_ == 1:
                        localctx = BBxParser.PowExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 435
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 436
                        self.match(BBxParser.POW)
                        self.state = 437
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = BBxParser.MulExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 438
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 439
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==51 or _la==52):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 440
                        self.expr(6)
                        pass

                    elif la_ == 3:
                        localctx = BBxParser.AddExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 441
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 442
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==53 or _la==54):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 443
                        self.expr(5)
                        pass

                    elif la_ == 4:
                        localctx = BBxParser.CmpExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 444
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 445
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2269814212194729984) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 446
                        self.expr(4)
                        pass

                    elif la_ == 5:
                        localctx = BBxParser.LogicExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 447
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 448
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==47 or _la==48):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 449
                        self.expr(3)
                        pass

             
                self.state = 454
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,50,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_primary

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumberLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMBER(self):
            return self.getToken(BBxParser.NUMBER, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumberLit" ):
                return visitor.visitNumberLit(self)
            else:
                return visitor.visitChildren(self)


    class StringLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringLit" ):
                return visitor.visitStringLit(self)
            else:
                return visitor.visitChildren(self)


    class HexLitContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def HEXSTRING(self):
            return self.getToken(BBxParser.HEXSTRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHexLit" ):
                return visitor.visitHexLit(self)
            else:
                return visitor.visitChildren(self)


    class MaskCallContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMaskCall" ):
                return visitor.visitMaskCall(self)
            else:
                return visitor.visitChildren(self)


    class UserFnCallContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FNNAME(self):
            return self.getToken(BBxParser.FNNAME, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUserFnCall" ):
                return visitor.visitUserFnCall(self)
            else:
                return visitor.visitChildren(self)


    class CallOrSubstrContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def AND(self):
            return self.getToken(BBxParser.AND, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)
        def fnEnd(self):
            return self.getTypedRuleContext(BBxParser.FnEndContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallOrSubstr" ):
                return visitor.visitCallOrSubstr(self)
            else:
                return visitor.visitChildren(self)


    class ArrayElemContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayElem" ):
                return visitor.visitArrayElem(self)
            else:
                return visitor.visitChildren(self)


    class FieldRefContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FIELDREF(self):
            return self.getToken(BBxParser.FIELDREF, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldRef" ):
                return visitor.visitFieldRef(self)
            else:
                return visitor.visitChildren(self)


    class VariableContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariable" ):
                return visitor.visitVariable(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(PrimaryContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.PrimaryContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)



    def primary(self):

        localctx = BBxParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 494
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
            if la_ == 1:
                localctx = BBxParser.NumberLitContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 455
                self.match(BBxParser.NUMBER)
                pass

            elif la_ == 2:
                localctx = BBxParser.StringLitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 456
                self.match(BBxParser.STRING)
                pass

            elif la_ == 3:
                localctx = BBxParser.HexLitContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 457
                self.match(BBxParser.HEXSTRING)
                pass

            elif la_ == 4:
                localctx = BBxParser.MaskCallContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 458
                self.match(BBxParser.IDENT)
                self.state = 459
                self.match(BBxParser.LPAREN)
                self.state = 460
                self.expr(0)
                self.state = 461
                self.match(BBxParser.COLON)
                self.state = 462
                self.expr(0)
                self.state = 463
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 5:
                localctx = BBxParser.UserFnCallContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 465
                self.match(BBxParser.FNNAME)
                self.state = 471
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
                if la_ == 1:
                    self.state = 466
                    self.match(BBxParser.LPAREN)
                    self.state = 468
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 492847305) != 0):
                        self.state = 467
                        self.exprList()


                    self.state = 470
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 6:
                localctx = BBxParser.CallOrSubstrContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 473
                _la = self._input.LA(1)
                if not(_la==47 or _la==75):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 474
                self.match(BBxParser.LPAREN)
                self.state = 476
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 492847305) != 0):
                    self.state = 475
                    self.exprList()


                self.state = 480
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 478
                    self.match(BBxParser.COMMA)
                    self.state = 479
                    self.fnEnd()


                self.state = 482
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 7:
                localctx = BBxParser.ArrayElemContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 483
                self.match(BBxParser.IDENT)
                self.state = 484
                self.match(BBxParser.LBRACK)
                self.state = 485
                self.exprList()
                self.state = 486
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 8:
                localctx = BBxParser.FieldRefContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 488
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 9:
                localctx = BBxParser.VariableContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 489
                self.match(BBxParser.IDENT)
                pass

            elif la_ == 10:
                localctx = BBxParser.ParensContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 490
                self.match(BBxParser.LPAREN)
                self.state = 491
                self.expr(0)
                self.state = 492
                self.match(BBxParser.RPAREN)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[24] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 2)
         




