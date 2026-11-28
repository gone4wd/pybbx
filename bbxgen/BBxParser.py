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
        4,1,73,416,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,1,0,5,0,44,8,0,10,0,12,0,47,9,0,1,0,1,0,1,1,3,1,52,8,1,1,1,
        3,1,55,8,1,1,1,3,1,58,8,1,1,1,1,1,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,
        4,5,4,70,8,4,10,4,12,4,73,9,4,1,4,3,4,76,8,4,1,5,3,5,79,8,5,1,5,
        1,5,1,5,1,5,1,5,1,5,3,5,87,8,5,1,5,1,5,1,5,3,5,92,8,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,3,5,102,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,3,5,115,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,3,5,131,8,5,1,5,1,5,3,5,135,8,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,3,5,158,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,166,8,5,10,5,12,5,
        169,9,5,1,5,1,5,1,5,1,5,5,5,175,8,5,10,5,12,5,178,9,5,1,5,1,5,1,
        5,1,5,1,5,3,5,185,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,196,
        8,5,10,5,12,5,199,9,5,1,5,1,5,3,5,203,8,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,
        5,226,8,5,1,5,3,5,229,8,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,237,8,5,1,
        5,3,5,240,8,5,1,5,1,5,1,5,3,5,245,8,5,1,6,1,6,1,6,5,6,250,8,6,10,
        6,12,6,253,9,6,1,7,1,7,3,7,257,8,7,1,8,1,8,1,9,1,9,1,9,5,9,264,8,
        9,10,9,12,9,267,9,9,1,10,3,10,270,8,10,1,10,1,10,3,10,274,8,10,1,
        11,1,11,1,11,5,11,279,8,11,10,11,12,11,282,9,11,1,12,1,12,1,12,3,
        12,287,8,12,5,12,289,8,12,10,12,12,12,292,9,12,1,13,1,13,3,13,296,
        8,13,1,14,1,14,1,14,1,14,5,14,302,8,14,10,14,12,14,305,9,14,1,14,
        1,14,1,15,1,15,1,15,1,15,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,
        1,16,1,16,3,16,323,8,16,1,16,1,16,1,16,1,16,3,16,329,8,16,1,17,1,
        17,1,17,5,17,334,8,17,10,17,12,17,337,9,17,1,18,1,18,1,18,1,18,1,
        18,1,18,1,18,1,18,1,18,1,18,1,18,1,18,1,18,3,18,352,8,18,1,19,1,
        19,1,19,1,19,3,19,358,8,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,
        19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,5,19,375,8,19,10,19,12,19,
        378,9,19,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,
        1,20,3,20,392,8,20,1,20,3,20,395,8,20,1,20,1,20,1,20,3,20,400,8,
        20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,3,
        20,414,8,20,1,20,0,1,38,21,0,2,4,6,8,10,12,14,16,18,20,22,24,26,
        28,30,32,34,36,38,40,0,10,1,0,62,63,2,0,2,2,31,31,1,0,21,22,2,0,
        64,64,69,69,2,0,39,39,69,69,2,0,46,46,49,50,1,0,47,48,1,0,49,50,
        1,0,51,56,1,0,43,44,495,0,45,1,0,0,0,2,51,1,0,0,0,4,61,1,0,0,0,6,
        63,1,0,0,0,8,66,1,0,0,0,10,244,1,0,0,0,12,246,1,0,0,0,14,256,1,0,
        0,0,16,258,1,0,0,0,18,260,1,0,0,0,20,273,1,0,0,0,22,275,1,0,0,0,
        24,283,1,0,0,0,26,295,1,0,0,0,28,297,1,0,0,0,30,308,1,0,0,0,32,328,
        1,0,0,0,34,330,1,0,0,0,36,351,1,0,0,0,38,357,1,0,0,0,40,413,1,0,
        0,0,42,44,3,2,1,0,43,42,1,0,0,0,44,47,1,0,0,0,45,43,1,0,0,0,45,46,
        1,0,0,0,46,48,1,0,0,0,47,45,1,0,0,0,48,49,5,0,0,1,49,1,1,0,0,0,50,
        52,3,4,2,0,51,50,1,0,0,0,51,52,1,0,0,0,52,54,1,0,0,0,53,55,3,6,3,
        0,54,53,1,0,0,0,54,55,1,0,0,0,55,57,1,0,0,0,56,58,3,8,4,0,57,56,
        1,0,0,0,57,58,1,0,0,0,58,59,1,0,0,0,59,60,5,72,0,0,60,3,1,0,0,0,
        61,62,5,64,0,0,62,5,1,0,0,0,63,64,5,69,0,0,64,65,5,63,0,0,65,7,1,
        0,0,0,66,71,3,10,5,0,67,68,7,0,0,0,68,70,3,10,5,0,69,67,1,0,0,0,
        70,73,1,0,0,0,71,69,1,0,0,0,71,72,1,0,0,0,72,75,1,0,0,0,73,71,1,
        0,0,0,74,76,7,0,0,0,75,74,1,0,0,0,75,76,1,0,0,0,76,9,1,0,0,0,77,
        79,5,1,0,0,78,77,1,0,0,0,78,79,1,0,0,0,79,80,1,0,0,0,80,81,3,32,
        16,0,81,82,5,56,0,0,82,83,3,38,19,0,83,245,1,0,0,0,84,86,7,1,0,0,
        85,87,3,24,12,0,86,85,1,0,0,0,86,87,1,0,0,0,87,245,1,0,0,0,88,89,
        7,1,0,0,89,91,3,28,14,0,90,92,3,24,12,0,91,90,1,0,0,0,91,92,1,0,
        0,0,92,245,1,0,0,0,93,94,7,1,0,0,94,95,5,33,0,0,95,96,3,28,14,0,
        96,97,3,38,19,0,97,245,1,0,0,0,98,101,5,3,0,0,99,100,5,65,0,0,100,
        102,5,61,0,0,101,99,1,0,0,0,101,102,1,0,0,0,102,103,1,0,0,0,103,
        245,3,34,17,0,104,105,5,3,0,0,105,106,3,28,14,0,106,107,3,34,17,
        0,107,245,1,0,0,0,108,109,5,4,0,0,109,110,3,38,19,0,110,111,5,5,
        0,0,111,114,3,8,4,0,112,113,5,6,0,0,113,115,3,8,4,0,114,112,1,0,
        0,0,114,115,1,0,0,0,115,245,1,0,0,0,116,117,5,4,0,0,117,118,3,38,
        19,0,118,119,5,5,0,0,119,245,1,0,0,0,120,245,5,6,0,0,121,245,5,7,
        0,0,122,123,5,8,0,0,123,124,5,69,0,0,124,125,5,56,0,0,125,126,3,
        38,19,0,126,127,5,9,0,0,127,130,3,38,19,0,128,129,5,10,0,0,129,131,
        3,38,19,0,130,128,1,0,0,0,130,131,1,0,0,0,131,245,1,0,0,0,132,134,
        5,11,0,0,133,135,5,69,0,0,134,133,1,0,0,0,134,135,1,0,0,0,135,245,
        1,0,0,0,136,137,5,12,0,0,137,245,3,38,19,0,138,245,5,13,0,0,139,
        245,5,14,0,0,140,141,5,15,0,0,141,245,3,38,19,0,142,143,5,16,0,0,
        143,245,3,38,19,0,144,145,5,17,0,0,145,245,5,18,0,0,146,147,5,17,
        0,0,147,245,3,38,19,0,148,245,5,18,0,0,149,245,5,19,0,0,150,245,
        5,20,0,0,151,152,5,21,0,0,152,245,3,16,8,0,153,154,5,22,0,0,154,
        245,3,16,8,0,155,157,5,23,0,0,156,158,3,38,19,0,157,156,1,0,0,0,
        157,158,1,0,0,0,158,245,1,0,0,0,159,160,5,24,0,0,160,161,3,38,19,
        0,161,162,7,2,0,0,162,167,3,16,8,0,163,164,5,61,0,0,164,166,3,16,
        8,0,165,163,1,0,0,0,166,169,1,0,0,0,167,165,1,0,0,0,167,168,1,0,
        0,0,168,245,1,0,0,0,169,167,1,0,0,0,170,171,5,25,0,0,171,176,3,36,
        18,0,172,173,5,61,0,0,173,175,3,36,18,0,174,172,1,0,0,0,175,178,
        1,0,0,0,176,174,1,0,0,0,176,177,1,0,0,0,177,245,1,0,0,0,178,176,
        1,0,0,0,179,180,5,26,0,0,180,245,3,34,17,0,181,182,5,26,0,0,182,
        184,3,28,14,0,183,185,3,34,17,0,184,183,1,0,0,0,184,185,1,0,0,0,
        185,245,1,0,0,0,186,187,5,26,0,0,187,188,5,33,0,0,188,189,3,28,14,
        0,189,190,3,32,16,0,190,245,1,0,0,0,191,192,5,27,0,0,192,197,3,20,
        10,0,193,194,5,61,0,0,194,196,3,20,10,0,195,193,1,0,0,0,196,199,
        1,0,0,0,197,195,1,0,0,0,197,198,1,0,0,0,198,245,1,0,0,0,199,197,
        1,0,0,0,200,202,5,28,0,0,201,203,3,16,8,0,202,201,1,0,0,0,202,203,
        1,0,0,0,203,245,1,0,0,0,204,205,5,29,0,0,205,206,3,28,14,0,206,207,
        3,38,19,0,207,245,1,0,0,0,208,209,5,41,0,0,209,245,3,12,6,0,210,
        211,5,42,0,0,211,245,3,12,6,0,212,213,5,30,0,0,213,245,3,28,14,0,
        214,215,5,32,0,0,215,245,3,28,14,0,216,217,5,34,0,0,217,245,3,16,
        8,0,218,245,5,35,0,0,219,220,5,36,0,0,220,245,3,38,19,0,221,222,
        5,37,0,0,222,228,5,68,0,0,223,225,5,57,0,0,224,226,3,18,9,0,225,
        224,1,0,0,0,225,226,1,0,0,0,226,227,1,0,0,0,227,229,5,58,0,0,228,
        223,1,0,0,0,228,229,1,0,0,0,229,230,1,0,0,0,230,231,5,56,0,0,231,
        245,3,38,19,0,232,233,5,37,0,0,233,239,5,68,0,0,234,236,5,57,0,0,
        235,237,3,18,9,0,236,235,1,0,0,0,236,237,1,0,0,0,237,238,1,0,0,0,
        238,240,5,58,0,0,239,234,1,0,0,0,239,240,1,0,0,0,240,245,1,0,0,0,
        241,245,5,38,0,0,242,245,5,39,0,0,243,245,5,40,0,0,244,78,1,0,0,
        0,244,84,1,0,0,0,244,88,1,0,0,0,244,93,1,0,0,0,244,98,1,0,0,0,244,
        104,1,0,0,0,244,108,1,0,0,0,244,116,1,0,0,0,244,120,1,0,0,0,244,
        121,1,0,0,0,244,122,1,0,0,0,244,132,1,0,0,0,244,136,1,0,0,0,244,
        138,1,0,0,0,244,139,1,0,0,0,244,140,1,0,0,0,244,142,1,0,0,0,244,
        144,1,0,0,0,244,146,1,0,0,0,244,148,1,0,0,0,244,149,1,0,0,0,244,
        150,1,0,0,0,244,151,1,0,0,0,244,153,1,0,0,0,244,155,1,0,0,0,244,
        159,1,0,0,0,244,170,1,0,0,0,244,179,1,0,0,0,244,181,1,0,0,0,244,
        186,1,0,0,0,244,191,1,0,0,0,244,200,1,0,0,0,244,204,1,0,0,0,244,
        208,1,0,0,0,244,210,1,0,0,0,244,212,1,0,0,0,244,214,1,0,0,0,244,
        216,1,0,0,0,244,218,1,0,0,0,244,219,1,0,0,0,244,221,1,0,0,0,244,
        232,1,0,0,0,244,241,1,0,0,0,244,242,1,0,0,0,244,243,1,0,0,0,245,
        11,1,0,0,0,246,251,3,38,19,0,247,248,5,61,0,0,248,250,3,14,7,0,249,
        247,1,0,0,0,250,253,1,0,0,0,251,249,1,0,0,0,251,252,1,0,0,0,252,
        13,1,0,0,0,253,251,1,0,0,0,254,257,3,30,15,0,255,257,3,38,19,0,256,
        254,1,0,0,0,256,255,1,0,0,0,257,15,1,0,0,0,258,259,7,3,0,0,259,17,
        1,0,0,0,260,265,5,69,0,0,261,262,5,61,0,0,262,264,5,69,0,0,263,261,
        1,0,0,0,264,267,1,0,0,0,265,263,1,0,0,0,265,266,1,0,0,0,266,19,1,
        0,0,0,267,265,1,0,0,0,268,270,5,50,0,0,269,268,1,0,0,0,269,270,1,
        0,0,0,270,271,1,0,0,0,271,274,5,64,0,0,272,274,5,65,0,0,273,269,
        1,0,0,0,273,272,1,0,0,0,274,21,1,0,0,0,275,280,3,38,19,0,276,277,
        5,61,0,0,277,279,3,38,19,0,278,276,1,0,0,0,279,282,1,0,0,0,280,278,
        1,0,0,0,280,281,1,0,0,0,281,23,1,0,0,0,282,280,1,0,0,0,283,290,3,
        26,13,0,284,286,5,61,0,0,285,287,3,26,13,0,286,285,1,0,0,0,286,287,
        1,0,0,0,287,289,1,0,0,0,288,284,1,0,0,0,289,292,1,0,0,0,290,288,
        1,0,0,0,290,291,1,0,0,0,291,25,1,0,0,0,292,290,1,0,0,0,293,296,3,
        38,19,0,294,296,5,66,0,0,295,293,1,0,0,0,295,294,1,0,0,0,296,27,
        1,0,0,0,297,298,5,57,0,0,298,303,3,38,19,0,299,300,5,61,0,0,300,
        302,3,30,15,0,301,299,1,0,0,0,302,305,1,0,0,0,303,301,1,0,0,0,303,
        304,1,0,0,0,304,306,1,0,0,0,305,303,1,0,0,0,306,307,5,58,0,0,307,
        29,1,0,0,0,308,309,7,4,0,0,309,310,5,56,0,0,310,311,3,38,19,0,311,
        31,1,0,0,0,312,313,5,69,0,0,313,314,5,59,0,0,314,315,3,22,11,0,315,
        316,5,60,0,0,316,329,1,0,0,0,317,318,5,69,0,0,318,319,5,57,0,0,319,
        322,3,38,19,0,320,321,5,61,0,0,321,323,3,38,19,0,322,320,1,0,0,0,
        322,323,1,0,0,0,323,324,1,0,0,0,324,325,5,58,0,0,325,329,1,0,0,0,
        326,329,5,67,0,0,327,329,5,69,0,0,328,312,1,0,0,0,328,317,1,0,0,
        0,328,326,1,0,0,0,328,327,1,0,0,0,329,33,1,0,0,0,330,335,3,32,16,
        0,331,332,5,61,0,0,332,334,3,32,16,0,333,331,1,0,0,0,334,337,1,0,
        0,0,335,333,1,0,0,0,335,336,1,0,0,0,336,35,1,0,0,0,337,335,1,0,0,
        0,338,339,5,69,0,0,339,340,5,59,0,0,340,341,3,22,11,0,341,342,5,
        60,0,0,342,352,1,0,0,0,343,344,5,69,0,0,344,345,5,57,0,0,345,346,
        3,38,19,0,346,347,5,58,0,0,347,352,1,0,0,0,348,349,5,69,0,0,349,
        350,5,63,0,0,350,352,3,38,19,0,351,338,1,0,0,0,351,343,1,0,0,0,351,
        348,1,0,0,0,352,37,1,0,0,0,353,354,6,19,-1,0,354,355,7,5,0,0,355,
        358,3,38,19,7,356,358,3,40,20,0,357,353,1,0,0,0,357,356,1,0,0,0,
        358,376,1,0,0,0,359,360,10,6,0,0,360,361,5,45,0,0,361,375,3,38,19,
        7,362,363,10,5,0,0,363,364,7,6,0,0,364,375,3,38,19,6,365,366,10,
        4,0,0,366,367,7,7,0,0,367,375,3,38,19,5,368,369,10,3,0,0,369,370,
        7,8,0,0,370,375,3,38,19,4,371,372,10,2,0,0,372,373,7,9,0,0,373,375,
        3,38,19,3,374,359,1,0,0,0,374,362,1,0,0,0,374,365,1,0,0,0,374,368,
        1,0,0,0,374,371,1,0,0,0,375,378,1,0,0,0,376,374,1,0,0,0,376,377,
        1,0,0,0,377,39,1,0,0,0,378,376,1,0,0,0,379,414,5,64,0,0,380,414,
        5,65,0,0,381,382,5,69,0,0,382,383,5,57,0,0,383,384,3,38,19,0,384,
        385,5,63,0,0,385,386,3,38,19,0,386,387,5,58,0,0,387,414,1,0,0,0,
        388,394,5,68,0,0,389,391,5,57,0,0,390,392,3,22,11,0,391,390,1,0,
        0,0,391,392,1,0,0,0,392,393,1,0,0,0,393,395,5,58,0,0,394,389,1,0,
        0,0,394,395,1,0,0,0,395,414,1,0,0,0,396,397,5,69,0,0,397,399,5,57,
        0,0,398,400,3,22,11,0,399,398,1,0,0,0,399,400,1,0,0,0,400,401,1,
        0,0,0,401,414,5,58,0,0,402,403,5,69,0,0,403,404,5,59,0,0,404,405,
        3,22,11,0,405,406,5,60,0,0,406,414,1,0,0,0,407,414,5,67,0,0,408,
        414,5,69,0,0,409,410,5,57,0,0,410,411,3,38,19,0,411,412,5,58,0,0,
        412,414,1,0,0,0,413,379,1,0,0,0,413,380,1,0,0,0,413,381,1,0,0,0,
        413,388,1,0,0,0,413,396,1,0,0,0,413,402,1,0,0,0,413,407,1,0,0,0,
        413,408,1,0,0,0,413,409,1,0,0,0,414,41,1,0,0,0,45,45,51,54,57,71,
        75,78,86,91,101,114,130,134,157,167,176,184,197,202,225,228,236,
        239,244,251,256,265,269,273,280,286,290,295,303,322,328,335,351,
        357,374,376,391,394,399,413
    ]

class BBxParser ( Parser ):

    grammarFileName = "BBxParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'LET'", "'PRINT'", "'INPUT'", "'IF'", 
                     "'THEN'", "'ELSE'", "'ENDIF'", "'FOR'", "'TO'", "'STEP'", 
                     "'NEXT'", "'WHILE'", "'WEND'", "'REPEAT'", "'UNTIL'", 
                     "'SWITCH'", "'CASE'", "'DEFAULT'", "'BREAK'", "'SWEND'", 
                     "'GOTO'", "'GOSUB'", "'RETURN'", "'ON'", "'DIM'", "'READ'", 
                     "'DATA'", "'RESTORE'", "'OPEN'", "'CLOSE'", "'WRITE'", 
                     "'REMOVE'", "'RECORD'", "'SETERR'", "'RETRY'", "'PRECISION'", 
                     "'DEF'", "'FNEND'", "'END'", "'STOP'", "'SERIAL'", 
                     "'MKEYED'", "'AND'", "'OR'", "'^'", "'!'", "'*'", "'/'", 
                     "'+'", "'-'", "'<='", "'>='", "'<>'", "'<'", "'>'", 
                     "'='", "'('", "')'", "'['", "']'", "','", "';'", "':'" ]

    symbolicNames = [ "<INVALID>", "LET", "PRINT", "INPUT", "IF", "THEN", 
                      "ELSE", "ENDIF", "FOR", "TO", "STEP", "NEXT", "WHILE", 
                      "WEND", "REPEAT", "UNTIL", "SWITCH", "CASE", "DEFAULT", 
                      "BREAK", "SWEND", "GOTO", "GOSUB", "RETURN", "ON", 
                      "DIM", "READ", "DATA", "RESTORE", "OPEN", "CLOSE", 
                      "WRITE", "REMOVE", "RECORD", "SETERR", "RETRY", "PRECISION", 
                      "DEF", "FNEND", "END", "STOP", "SERIAL", "MKEYED", 
                      "AND", "OR", "POW", "BANG", "STAR", "SLASH", "PLUS", 
                      "MINUS", "LE", "GE", "NE", "LT", "GT", "EQ", "LPAREN", 
                      "RPAREN", "LBRACK", "RBRACK", "COMMA", "SEMI", "COLON", 
                      "NUMBER", "STRING", "MNEMONIC", "FIELDREF", "FNNAME", 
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
    RULE_printList = 12
    RULE_printItem = 13
    RULE_ioOpts = 14
    RULE_ioOpt = 15
    RULE_lvalue = 16
    RULE_lvalueList = 17
    RULE_dimItem = 18
    RULE_expr = 19
    RULE_primary = 20

    ruleNames =  [ "program", "line", "lineNumber", "label", "statementList", 
                   "statement", "createArgs", "createArg", "target", "paramList", 
                   "dataItem", "exprList", "printList", "printItem", "ioOpts", 
                   "ioOpt", "lvalue", "lvalueList", "dimItem", "expr", "primary" ]

    EOF = Token.EOF
    LET=1
    PRINT=2
    INPUT=3
    IF=4
    THEN=5
    ELSE=6
    ENDIF=7
    FOR=8
    TO=9
    STEP=10
    NEXT=11
    WHILE=12
    WEND=13
    REPEAT=14
    UNTIL=15
    SWITCH=16
    CASE=17
    DEFAULT=18
    BREAK=19
    SWEND=20
    GOTO=21
    GOSUB=22
    RETURN=23
    ON=24
    DIM=25
    READ=26
    DATA=27
    RESTORE=28
    OPEN=29
    CLOSE=30
    WRITE=31
    REMOVE=32
    RECORD=33
    SETERR=34
    RETRY=35
    PRECISION=36
    DEF=37
    FNEND=38
    END=39
    STOP=40
    SERIAL=41
    MKEYED=42
    AND=43
    OR=44
    POW=45
    BANG=46
    STAR=47
    SLASH=48
    PLUS=49
    MINUS=50
    LE=51
    GE=52
    NE=53
    LT=54
    GT=55
    EQ=56
    LPAREN=57
    RPAREN=58
    LBRACK=59
    RBRACK=60
    COMMA=61
    SEMI=62
    COLON=63
    NUMBER=64
    STRING=65
    MNEMONIC=66
    FIELDREF=67
    FNNAME=68
    IDENT=69
    CONTINUATION=70
    REMARK=71
    NEWLINE=72
    WS=73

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
            self.state = 45
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 8787503086046) != 0) or ((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 297) != 0):
                self.state = 42
                self.line()
                self.state = 47
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 48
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
            self.state = 51
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==64:
                self.state = 50
                self.lineNumber()


            self.state = 54
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 53
                self.label()


            self.state = 57
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8787503086046) != 0) or _la==67 or _la==69:
                self.state = 56
                self.statementList()


            self.state = 59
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
            self.state = 61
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
            self.state = 63
            self.match(BBxParser.IDENT)
            self.state = 64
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

        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COLON)
            else:
                return self.getToken(BBxParser.COLON, i)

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
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 66
            self.statement()
            self.state = 71
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 67
                    _la = self._input.LA(1)
                    if not(_la==62 or _la==63):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 68
                    self.statement() 
                self.state = 73
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

            self.state = 75
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.state = 74
                _la = self._input.LA(1)
                if not(_la==62 or _la==63):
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

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)
        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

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

        def READ(self):
            return self.getToken(BBxParser.READ, 0)
        def lvalueList(self):
            return self.getTypedRuleContext(BBxParser.LvalueListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReadDataStmt" ):
                return visitor.visitReadDataStmt(self)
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
            self.state = 244
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
            if la_ == 1:
                localctx = BBxParser.AssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 78
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==1:
                    self.state = 77
                    self.match(BBxParser.LET)


                self.state = 80
                self.lvalue()
                self.state = 81
                self.match(BBxParser.EQ)
                self.state = 82
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BBxParser.PrintStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 84
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==31):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 16517145) != 0):
                    self.state = 85
                    self.printList()


                pass

            elif la_ == 3:
                localctx = BBxParser.PrintFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 88
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==31):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 89
                self.ioOpts()
                self.state = 91
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 16517145) != 0):
                    self.state = 90
                    self.printList()


                pass

            elif la_ == 4:
                localctx = BBxParser.WriteRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 93
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==31):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 94
                self.match(BBxParser.RECORD)
                self.state = 95
                self.ioOpts()
                self.state = 96
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BBxParser.InputStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 98
                self.match(BBxParser.INPUT)
                self.state = 101
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 99
                    self.match(BBxParser.STRING)
                    self.state = 100
                    self.match(BBxParser.COMMA)


                self.state = 103
                self.lvalueList()
                pass

            elif la_ == 6:
                localctx = BBxParser.InputFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 104
                self.match(BBxParser.INPUT)
                self.state = 105
                self.ioOpts()
                self.state = 106
                self.lvalueList()
                pass

            elif la_ == 7:
                localctx = BBxParser.IfInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 108
                self.match(BBxParser.IF)
                self.state = 109
                self.expr(0)
                self.state = 110
                self.match(BBxParser.THEN)
                self.state = 111
                self.statementList()
                self.state = 114
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 112
                    self.match(BBxParser.ELSE)
                    self.state = 113
                    self.statementList()


                pass

            elif la_ == 8:
                localctx = BBxParser.IfBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 116
                self.match(BBxParser.IF)
                self.state = 117
                self.expr(0)
                self.state = 118
                self.match(BBxParser.THEN)
                pass

            elif la_ == 9:
                localctx = BBxParser.ElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 120
                self.match(BBxParser.ELSE)
                pass

            elif la_ == 10:
                localctx = BBxParser.EndifStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 121
                self.match(BBxParser.ENDIF)
                pass

            elif la_ == 11:
                localctx = BBxParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 122
                self.match(BBxParser.FOR)
                self.state = 123
                self.match(BBxParser.IDENT)
                self.state = 124
                self.match(BBxParser.EQ)
                self.state = 125
                self.expr(0)
                self.state = 126
                self.match(BBxParser.TO)
                self.state = 127
                self.expr(0)
                self.state = 130
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==10:
                    self.state = 128
                    self.match(BBxParser.STEP)
                    self.state = 129
                    self.expr(0)


                pass

            elif la_ == 12:
                localctx = BBxParser.NextStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 132
                self.match(BBxParser.NEXT)
                self.state = 134
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==69:
                    self.state = 133
                    self.match(BBxParser.IDENT)


                pass

            elif la_ == 13:
                localctx = BBxParser.WhileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 136
                self.match(BBxParser.WHILE)
                self.state = 137
                self.expr(0)
                pass

            elif la_ == 14:
                localctx = BBxParser.WendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 138
                self.match(BBxParser.WEND)
                pass

            elif la_ == 15:
                localctx = BBxParser.RepeatStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 15)
                self.state = 139
                self.match(BBxParser.REPEAT)
                pass

            elif la_ == 16:
                localctx = BBxParser.UntilStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 16)
                self.state = 140
                self.match(BBxParser.UNTIL)
                self.state = 141
                self.expr(0)
                pass

            elif la_ == 17:
                localctx = BBxParser.SwitchStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 17)
                self.state = 142
                self.match(BBxParser.SWITCH)
                self.state = 143
                self.expr(0)
                pass

            elif la_ == 18:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 18)
                self.state = 144
                self.match(BBxParser.CASE)
                self.state = 145
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 19:
                localctx = BBxParser.CaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 19)
                self.state = 146
                self.match(BBxParser.CASE)
                self.state = 147
                self.expr(0)
                pass

            elif la_ == 20:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 20)
                self.state = 148
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 21:
                localctx = BBxParser.BreakStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 21)
                self.state = 149
                self.match(BBxParser.BREAK)
                pass

            elif la_ == 22:
                localctx = BBxParser.SwendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 22)
                self.state = 150
                self.match(BBxParser.SWEND)
                pass

            elif la_ == 23:
                localctx = BBxParser.GotoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 23)
                self.state = 151
                self.match(BBxParser.GOTO)
                self.state = 152
                self.target()
                pass

            elif la_ == 24:
                localctx = BBxParser.GosubStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 24)
                self.state = 153
                self.match(BBxParser.GOSUB)
                self.state = 154
                self.target()
                pass

            elif la_ == 25:
                localctx = BBxParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 25)
                self.state = 155
                self.match(BBxParser.RETURN)
                self.state = 157
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 15468569) != 0):
                    self.state = 156
                    self.expr(0)


                pass

            elif la_ == 26:
                localctx = BBxParser.OnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 26)
                self.state = 159
                self.match(BBxParser.ON)
                self.state = 160
                self.expr(0)
                self.state = 161
                _la = self._input.LA(1)
                if not(_la==21 or _la==22):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 162
                self.target()
                self.state = 167
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==61:
                    self.state = 163
                    self.match(BBxParser.COMMA)
                    self.state = 164
                    self.target()
                    self.state = 169
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 27:
                localctx = BBxParser.DimStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 27)
                self.state = 170
                self.match(BBxParser.DIM)
                self.state = 171
                self.dimItem()
                self.state = 176
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==61:
                    self.state = 172
                    self.match(BBxParser.COMMA)
                    self.state = 173
                    self.dimItem()
                    self.state = 178
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 28:
                localctx = BBxParser.ReadDataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 28)
                self.state = 179
                self.match(BBxParser.READ)
                self.state = 180
                self.lvalueList()
                pass

            elif la_ == 29:
                localctx = BBxParser.ReadFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 29)
                self.state = 181
                self.match(BBxParser.READ)
                self.state = 182
                self.ioOpts()
                self.state = 184
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==67 or _la==69:
                    self.state = 183
                    self.lvalueList()


                pass

            elif la_ == 30:
                localctx = BBxParser.ReadRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 30)
                self.state = 186
                self.match(BBxParser.READ)
                self.state = 187
                self.match(BBxParser.RECORD)
                self.state = 188
                self.ioOpts()
                self.state = 189
                self.lvalue()
                pass

            elif la_ == 31:
                localctx = BBxParser.DataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 31)
                self.state = 191
                self.match(BBxParser.DATA)
                self.state = 192
                self.dataItem()
                self.state = 197
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==61:
                    self.state = 193
                    self.match(BBxParser.COMMA)
                    self.state = 194
                    self.dataItem()
                    self.state = 199
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 32:
                localctx = BBxParser.RestoreStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 32)
                self.state = 200
                self.match(BBxParser.RESTORE)
                self.state = 202
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64 or _la==69:
                    self.state = 201
                    self.target()


                pass

            elif la_ == 33:
                localctx = BBxParser.OpenStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 33)
                self.state = 204
                self.match(BBxParser.OPEN)
                self.state = 205
                self.ioOpts()
                self.state = 206
                self.expr(0)
                pass

            elif la_ == 34:
                localctx = BBxParser.SerialStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 34)
                self.state = 208
                self.match(BBxParser.SERIAL)
                self.state = 209
                self.createArgs()
                pass

            elif la_ == 35:
                localctx = BBxParser.MkeyedStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 35)
                self.state = 210
                self.match(BBxParser.MKEYED)
                self.state = 211
                self.createArgs()
                pass

            elif la_ == 36:
                localctx = BBxParser.CloseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 36)
                self.state = 212
                self.match(BBxParser.CLOSE)
                self.state = 213
                self.ioOpts()
                pass

            elif la_ == 37:
                localctx = BBxParser.RemoveStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 37)
                self.state = 214
                self.match(BBxParser.REMOVE)
                self.state = 215
                self.ioOpts()
                pass

            elif la_ == 38:
                localctx = BBxParser.SeterrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 38)
                self.state = 216
                self.match(BBxParser.SETERR)
                self.state = 217
                self.target()
                pass

            elif la_ == 39:
                localctx = BBxParser.RetryStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 39)
                self.state = 218
                self.match(BBxParser.RETRY)
                pass

            elif la_ == 40:
                localctx = BBxParser.PrecisionStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 40)
                self.state = 219
                self.match(BBxParser.PRECISION)
                self.state = 220
                self.expr(0)
                pass

            elif la_ == 41:
                localctx = BBxParser.DefInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 41)
                self.state = 221
                self.match(BBxParser.DEF)
                self.state = 222
                self.match(BBxParser.FNNAME)
                self.state = 228
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==57:
                    self.state = 223
                    self.match(BBxParser.LPAREN)
                    self.state = 225
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==69:
                        self.state = 224
                        self.paramList()


                    self.state = 227
                    self.match(BBxParser.RPAREN)


                self.state = 230
                self.match(BBxParser.EQ)
                self.state = 231
                self.expr(0)
                pass

            elif la_ == 42:
                localctx = BBxParser.DefBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 42)
                self.state = 232
                self.match(BBxParser.DEF)
                self.state = 233
                self.match(BBxParser.FNNAME)
                self.state = 239
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==57:
                    self.state = 234
                    self.match(BBxParser.LPAREN)
                    self.state = 236
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==69:
                        self.state = 235
                        self.paramList()


                    self.state = 238
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 43:
                localctx = BBxParser.FnendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 43)
                self.state = 241
                self.match(BBxParser.FNEND)
                pass

            elif la_ == 44:
                localctx = BBxParser.EndStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 44)
                self.state = 242
                self.match(BBxParser.END)
                pass

            elif la_ == 45:
                localctx = BBxParser.StopStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 45)
                self.state = 243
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
            self.state = 246
            self.expr(0)
            self.state = 251
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 247
                self.match(BBxParser.COMMA)
                self.state = 248
                self.createArg()
                self.state = 253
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
            self.state = 256
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 254
                self.ioOpt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 255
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
            self.state = 258
            _la = self._input.LA(1)
            if not(_la==64 or _la==69):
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
            self.state = 260
            self.match(BBxParser.IDENT)
            self.state = 265
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 261
                self.match(BBxParser.COMMA)
                self.state = 262
                self.match(BBxParser.IDENT)
                self.state = 267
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
            self.state = 273
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [50, 64]:
                self.enterOuterAlt(localctx, 1)
                self.state = 269
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 268
                    self.match(BBxParser.MINUS)


                self.state = 271
                self.match(BBxParser.NUMBER)
                pass
            elif token in [65]:
                self.enterOuterAlt(localctx, 2)
                self.state = 272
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
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 275
            self.expr(0)
            self.state = 280
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 276
                self.match(BBxParser.COMMA)
                self.state = 277
                self.expr(0)
                self.state = 282
                self._errHandler.sync(self)
                _la = self._input.LA(1)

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
        self.enterRule(localctx, 24, self.RULE_printList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 283
            self.printItem()
            self.state = 290
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 284
                self.match(BBxParser.COMMA)
                self.state = 286
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 16517145) != 0):
                    self.state = 285
                    self.printItem()


                self.state = 292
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

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def MNEMONIC(self):
            return self.getToken(BBxParser.MNEMONIC, 0)

        def getRuleIndex(self):
            return BBxParser.RULE_printItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintItem" ):
                return visitor.visitPrintItem(self)
            else:
                return visitor.visitChildren(self)




    def printItem(self):

        localctx = BBxParser.PrintItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_printItem)
        try:
            self.state = 295
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [46, 49, 50, 57, 64, 65, 67, 68, 69]:
                self.enterOuterAlt(localctx, 1)
                self.state = 293
                self.expr(0)
                pass
            elif token in [66]:
                self.enterOuterAlt(localctx, 2)
                self.state = 294
                self.match(BBxParser.MNEMONIC)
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
        self.enterRule(localctx, 28, self.RULE_ioOpts)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 297
            self.match(BBxParser.LPAREN)
            self.state = 298
            self.expr(0)
            self.state = 303
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 299
                self.match(BBxParser.COMMA)
                self.state = 300
                self.ioOpt()
                self.state = 305
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 306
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
        self.enterRule(localctx, 30, self.RULE_ioOpt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 308
            _la = self._input.LA(1)
            if not(_la==39 or _la==69):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 309
            self.match(BBxParser.EQ)
            self.state = 310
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
        self.enterRule(localctx, 32, self.RULE_lvalue)
        self._la = 0 # Token type
        try:
            self.state = 328
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                localctx = BBxParser.ArrayLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 312
                self.match(BBxParser.IDENT)
                self.state = 313
                self.match(BBxParser.LBRACK)
                self.state = 314
                self.exprList()
                self.state = 315
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.SubstrLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 317
                self.match(BBxParser.IDENT)
                self.state = 318
                self.match(BBxParser.LPAREN)
                self.state = 319
                self.expr(0)
                self.state = 322
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==61:
                    self.state = 320
                    self.match(BBxParser.COMMA)
                    self.state = 321
                    self.expr(0)


                self.state = 324
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.FieldLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 326
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 4:
                localctx = BBxParser.VarLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 327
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
        self.enterRule(localctx, 34, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 330
            self.lvalue()
            self.state = 335
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==61:
                self.state = 331
                self.match(BBxParser.COMMA)
                self.state = 332
                self.lvalue()
                self.state = 337
                self._errHandler.sync(self)
                _la = self._input.LA(1)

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
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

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
        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)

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
        self.enterRule(localctx, 36, self.RULE_dimItem)
        try:
            self.state = 351
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                localctx = BBxParser.DimArrayContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 338
                self.match(BBxParser.IDENT)
                self.state = 339
                self.match(BBxParser.LBRACK)
                self.state = 340
                self.exprList()
                self.state = 341
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.DimStringContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 343
                self.match(BBxParser.IDENT)
                self.state = 344
                self.match(BBxParser.LPAREN)
                self.state = 345
                self.expr(0)
                self.state = 346
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.DimTemplateContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 348
                self.match(BBxParser.IDENT)
                self.state = 349
                self.match(BBxParser.COLON)
                self.state = 350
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
        _startState = 38
        self.enterRecursionRule(localctx, 38, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 357
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [46, 49, 50]:
                localctx = BBxParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 354
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1759218604441600) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 355
                self.expr(7)
                pass
            elif token in [57, 64, 65, 67, 68, 69]:
                localctx = BBxParser.PrimaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 356
                self.primary()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 376
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,40,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 374
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
                    if la_ == 1:
                        localctx = BBxParser.PowExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 359
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 360
                        self.match(BBxParser.POW)
                        self.state = 361
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = BBxParser.MulExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 362
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 363
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==47 or _la==48):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 364
                        self.expr(6)
                        pass

                    elif la_ == 3:
                        localctx = BBxParser.AddExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 365
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 366
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==49 or _la==50):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 367
                        self.expr(5)
                        pass

                    elif la_ == 4:
                        localctx = BBxParser.CmpExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 368
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 369
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 141863388262170624) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 370
                        self.expr(4)
                        pass

                    elif la_ == 5:
                        localctx = BBxParser.LogicExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 371
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 372
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==43 or _la==44):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 373
                        self.expr(3)
                        pass

             
                self.state = 378
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,40,self._ctx)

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

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def exprList(self):
            return self.getTypedRuleContext(BBxParser.ExprListContext,0)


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
        self.enterRule(localctx, 40, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 413
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,44,self._ctx)
            if la_ == 1:
                localctx = BBxParser.NumberLitContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 379
                self.match(BBxParser.NUMBER)
                pass

            elif la_ == 2:
                localctx = BBxParser.StringLitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 380
                self.match(BBxParser.STRING)
                pass

            elif la_ == 3:
                localctx = BBxParser.MaskCallContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 381
                self.match(BBxParser.IDENT)
                self.state = 382
                self.match(BBxParser.LPAREN)
                self.state = 383
                self.expr(0)
                self.state = 384
                self.match(BBxParser.COLON)
                self.state = 385
                self.expr(0)
                self.state = 386
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 4:
                localctx = BBxParser.UserFnCallContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 388
                self.match(BBxParser.FNNAME)
                self.state = 394
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,42,self._ctx)
                if la_ == 1:
                    self.state = 389
                    self.match(BBxParser.LPAREN)
                    self.state = 391
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 15468569) != 0):
                        self.state = 390
                        self.exprList()


                    self.state = 393
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 5:
                localctx = BBxParser.CallOrSubstrContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 396
                self.match(BBxParser.IDENT)
                self.state = 397
                self.match(BBxParser.LPAREN)
                self.state = 399
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 46)) & ~0x3f) == 0 and ((1 << (_la - 46)) & 15468569) != 0):
                    self.state = 398
                    self.exprList()


                self.state = 401
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 6:
                localctx = BBxParser.ArrayElemContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 402
                self.match(BBxParser.IDENT)
                self.state = 403
                self.match(BBxParser.LBRACK)
                self.state = 404
                self.exprList()
                self.state = 405
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 7:
                localctx = BBxParser.FieldRefContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 407
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 8:
                localctx = BBxParser.VariableContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 408
                self.match(BBxParser.IDENT)
                pass

            elif la_ == 9:
                localctx = BBxParser.ParensContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 409
                self.match(BBxParser.LPAREN)
                self.state = 410
                self.expr(0)
                self.state = 411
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
        self._predicates[19] = self.expr_sempred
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
         




