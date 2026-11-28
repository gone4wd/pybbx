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
        4,1,82,546,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,1,0,5,0,58,8,0,10,0,12,0,61,9,0,1,0,1,0,1,1,3,1,66,8,1,
        1,1,3,1,69,8,1,1,1,3,1,72,8,1,1,1,1,1,1,2,1,2,1,3,1,3,1,3,1,4,1,
        4,1,4,5,4,84,8,4,10,4,12,4,87,9,4,1,4,3,4,90,8,4,1,5,3,5,93,8,5,
        1,5,1,5,1,5,1,5,1,5,1,5,3,5,101,8,5,1,5,1,5,1,5,3,5,106,8,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,3,5,127,8,5,1,5,3,5,130,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,146,8,5,1,5,1,5,3,5,150,8,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,1,5,3,5,173,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,181,8,5,
        10,5,12,5,184,9,5,1,5,1,5,1,5,1,5,5,5,190,8,5,10,5,12,5,193,9,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,202,8,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,5,5,213,8,5,10,5,12,5,216,9,5,1,5,1,5,3,5,220,8,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,3,5,243,8,5,1,5,3,5,246,8,5,1,5,1,5,1,5,1,5,1,
        5,1,5,3,5,254,8,5,1,5,3,5,257,8,5,1,5,1,5,1,5,1,5,1,5,3,5,264,8,
        5,1,6,1,6,1,6,5,6,269,8,6,10,6,12,6,272,9,6,1,7,1,7,3,7,276,8,7,
        1,8,1,8,1,9,1,9,1,9,5,9,283,8,9,10,9,12,9,286,9,9,1,10,3,10,289,
        8,10,1,10,1,10,3,10,293,8,10,1,11,1,11,1,11,5,11,298,8,11,10,11,
        12,11,301,9,11,1,12,1,12,1,12,1,12,1,13,1,13,1,13,3,13,310,8,13,
        5,13,312,8,13,10,13,12,13,315,9,13,1,14,1,14,1,14,3,14,320,8,14,
        1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,3,14,332,8,14,
        1,15,1,15,1,15,1,15,1,15,3,15,339,8,15,1,16,1,16,1,16,1,16,1,16,
        3,16,346,8,16,1,16,1,16,1,17,1,17,1,17,5,17,353,8,17,10,17,12,17,
        356,9,17,1,18,1,18,1,18,1,18,1,18,1,18,5,18,364,8,18,10,18,12,18,
        367,9,18,1,18,1,18,3,18,371,8,18,1,18,1,18,1,18,1,18,1,18,1,18,1,
        18,1,18,1,18,1,18,1,18,3,18,384,8,18,1,19,1,19,1,19,1,19,1,19,1,
        19,1,19,1,19,1,19,1,19,3,19,396,8,19,1,20,1,20,1,20,1,20,5,20,402,
        8,20,10,20,12,20,405,9,20,1,20,1,20,1,21,1,21,1,21,1,21,1,22,1,22,
        1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,3,22,423,8,22,1,22,1,22,
        1,22,1,22,3,22,429,8,22,1,23,1,23,1,23,5,23,434,8,23,10,23,12,23,
        437,9,23,1,24,1,24,1,24,3,24,442,8,24,1,25,1,25,1,25,1,25,1,25,5,
        25,449,8,25,10,25,12,25,452,9,25,1,25,1,25,1,25,1,25,1,25,3,25,459,
        8,25,1,25,1,25,3,25,463,8,25,1,25,1,25,1,25,1,25,1,25,3,25,470,8,
        25,1,25,1,25,1,25,1,25,1,25,3,25,477,8,25,1,26,1,26,1,26,1,26,3,
        26,483,8,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,
        26,1,26,1,26,1,26,1,26,5,26,500,8,26,10,26,12,26,503,9,26,1,27,1,
        27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,3,27,518,
        8,27,1,27,3,27,521,8,27,1,27,1,27,1,27,3,27,526,8,27,1,27,1,27,3,
        27,530,8,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,27,1,
        27,1,27,3,27,544,8,27,1,27,0,1,52,28,0,2,4,6,8,10,12,14,16,18,20,
        22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,0,13,2,0,2,2,
        37,37,1,0,7,8,1,0,22,23,2,0,27,27,34,34,2,0,71,71,78,78,2,0,72,72,
        74,74,2,0,46,46,78,78,2,0,53,53,56,57,1,0,54,55,1,0,56,57,1,0,58,
        63,1,0,50,51,2,0,50,50,78,78,646,0,59,1,0,0,0,2,65,1,0,0,0,4,75,
        1,0,0,0,6,77,1,0,0,0,8,80,1,0,0,0,10,263,1,0,0,0,12,265,1,0,0,0,
        14,275,1,0,0,0,16,277,1,0,0,0,18,279,1,0,0,0,20,292,1,0,0,0,22,294,
        1,0,0,0,24,302,1,0,0,0,26,306,1,0,0,0,28,331,1,0,0,0,30,333,1,0,
        0,0,32,340,1,0,0,0,34,349,1,0,0,0,36,383,1,0,0,0,38,395,1,0,0,0,
        40,397,1,0,0,0,42,408,1,0,0,0,44,428,1,0,0,0,46,430,1,0,0,0,48,438,
        1,0,0,0,50,476,1,0,0,0,52,482,1,0,0,0,54,543,1,0,0,0,56,58,3,2,1,
        0,57,56,1,0,0,0,58,61,1,0,0,0,59,57,1,0,0,0,59,60,1,0,0,0,60,62,
        1,0,0,0,61,59,1,0,0,0,62,63,5,0,0,1,63,1,1,0,0,0,64,66,3,4,2,0,65,
        64,1,0,0,0,65,66,1,0,0,0,66,68,1,0,0,0,67,69,3,6,3,0,68,67,1,0,0,
        0,68,69,1,0,0,0,69,71,1,0,0,0,70,72,3,8,4,0,71,70,1,0,0,0,71,72,
        1,0,0,0,72,73,1,0,0,0,73,74,5,81,0,0,74,3,1,0,0,0,75,76,5,71,0,0,
        76,5,1,0,0,0,77,78,5,78,0,0,78,79,5,70,0,0,79,7,1,0,0,0,80,85,3,
        10,5,0,81,82,5,69,0,0,82,84,3,10,5,0,83,81,1,0,0,0,84,87,1,0,0,0,
        85,83,1,0,0,0,85,86,1,0,0,0,86,89,1,0,0,0,87,85,1,0,0,0,88,90,5,
        69,0,0,89,88,1,0,0,0,89,90,1,0,0,0,90,9,1,0,0,0,91,93,5,1,0,0,92,
        91,1,0,0,0,92,93,1,0,0,0,93,94,1,0,0,0,94,95,3,44,22,0,95,96,5,63,
        0,0,96,97,3,52,26,0,97,264,1,0,0,0,98,100,7,0,0,0,99,101,3,26,13,
        0,100,99,1,0,0,0,100,101,1,0,0,0,101,264,1,0,0,0,102,103,7,0,0,0,
        103,105,3,40,20,0,104,106,3,26,13,0,105,104,1,0,0,0,105,106,1,0,
        0,0,106,264,1,0,0,0,107,108,7,0,0,0,108,109,5,39,0,0,109,110,3,40,
        20,0,110,111,3,52,26,0,111,264,1,0,0,0,112,113,5,3,0,0,113,264,3,
        34,17,0,114,115,5,3,0,0,115,116,3,40,20,0,116,117,3,34,17,0,117,
        264,1,0,0,0,118,119,5,31,0,0,119,264,3,26,13,0,120,121,5,4,0,0,121,
        122,3,52,26,0,122,123,5,5,0,0,123,126,3,8,4,0,124,125,5,6,0,0,125,
        127,3,8,4,0,126,124,1,0,0,0,126,127,1,0,0,0,127,129,1,0,0,0,128,
        130,5,8,0,0,129,128,1,0,0,0,129,130,1,0,0,0,130,264,1,0,0,0,131,
        132,5,4,0,0,132,133,3,52,26,0,133,134,5,5,0,0,134,264,1,0,0,0,135,
        264,5,6,0,0,136,264,7,1,0,0,137,138,5,9,0,0,138,139,5,78,0,0,139,
        140,5,63,0,0,140,141,3,52,26,0,141,142,5,10,0,0,142,145,3,52,26,
        0,143,144,5,11,0,0,144,146,3,52,26,0,145,143,1,0,0,0,145,146,1,0,
        0,0,146,264,1,0,0,0,147,149,5,12,0,0,148,150,5,78,0,0,149,148,1,
        0,0,0,149,150,1,0,0,0,150,264,1,0,0,0,151,152,5,13,0,0,152,264,3,
        52,26,0,153,264,5,14,0,0,154,264,5,15,0,0,155,156,5,16,0,0,156,264,
        3,52,26,0,157,158,5,17,0,0,158,264,3,52,26,0,159,160,5,18,0,0,160,
        264,5,19,0,0,161,162,5,18,0,0,162,264,3,52,26,0,163,264,5,19,0,0,
        164,264,5,20,0,0,165,264,5,21,0,0,166,167,5,22,0,0,167,264,3,16,
        8,0,168,169,5,23,0,0,169,264,3,16,8,0,170,172,5,24,0,0,171,173,3,
        52,26,0,172,171,1,0,0,0,172,173,1,0,0,0,173,264,1,0,0,0,174,175,
        5,25,0,0,175,176,3,52,26,0,176,177,7,2,0,0,177,182,3,16,8,0,178,
        179,5,68,0,0,179,181,3,16,8,0,180,178,1,0,0,0,181,184,1,0,0,0,182,
        180,1,0,0,0,182,183,1,0,0,0,183,264,1,0,0,0,184,182,1,0,0,0,185,
        186,5,26,0,0,186,191,3,50,25,0,187,188,5,68,0,0,188,190,3,50,25,
        0,189,187,1,0,0,0,190,193,1,0,0,0,191,189,1,0,0,0,191,192,1,0,0,
        0,192,264,1,0,0,0,193,191,1,0,0,0,194,195,7,3,0,0,195,264,3,34,17,
        0,196,197,5,30,0,0,197,264,3,16,8,0,198,199,5,27,0,0,199,201,3,40,
        20,0,200,202,3,34,17,0,201,200,1,0,0,0,201,202,1,0,0,0,202,264,1,
        0,0,0,203,204,5,27,0,0,204,205,5,39,0,0,205,206,3,40,20,0,206,207,
        3,44,22,0,207,264,1,0,0,0,208,209,5,28,0,0,209,214,3,20,10,0,210,
        211,5,68,0,0,211,213,3,20,10,0,212,210,1,0,0,0,213,216,1,0,0,0,214,
        212,1,0,0,0,214,215,1,0,0,0,215,264,1,0,0,0,216,214,1,0,0,0,217,
        219,5,29,0,0,218,220,3,16,8,0,219,218,1,0,0,0,219,220,1,0,0,0,220,
        264,1,0,0,0,221,222,5,35,0,0,222,223,3,40,20,0,223,224,3,52,26,0,
        224,264,1,0,0,0,225,226,5,48,0,0,226,264,3,12,6,0,227,228,5,49,0,
        0,228,264,3,12,6,0,229,230,5,36,0,0,230,264,3,40,20,0,231,232,5,
        38,0,0,232,264,3,40,20,0,233,234,5,40,0,0,234,264,3,16,8,0,235,264,
        5,41,0,0,236,237,5,42,0,0,237,264,3,52,26,0,238,239,5,43,0,0,239,
        245,5,77,0,0,240,242,5,64,0,0,241,243,3,18,9,0,242,241,1,0,0,0,242,
        243,1,0,0,0,243,244,1,0,0,0,244,246,5,65,0,0,245,240,1,0,0,0,245,
        246,1,0,0,0,246,247,1,0,0,0,247,248,5,63,0,0,248,264,3,52,26,0,249,
        250,5,43,0,0,250,256,5,77,0,0,251,253,5,64,0,0,252,254,3,18,9,0,
        253,252,1,0,0,0,253,254,1,0,0,0,254,255,1,0,0,0,255,257,5,65,0,0,
        256,251,1,0,0,0,256,257,1,0,0,0,257,264,1,0,0,0,258,264,5,44,0,0,
        259,260,5,45,0,0,260,264,3,52,26,0,261,264,5,46,0,0,262,264,5,47,
        0,0,263,92,1,0,0,0,263,98,1,0,0,0,263,102,1,0,0,0,263,107,1,0,0,
        0,263,112,1,0,0,0,263,114,1,0,0,0,263,118,1,0,0,0,263,120,1,0,0,
        0,263,131,1,0,0,0,263,135,1,0,0,0,263,136,1,0,0,0,263,137,1,0,0,
        0,263,147,1,0,0,0,263,151,1,0,0,0,263,153,1,0,0,0,263,154,1,0,0,
        0,263,155,1,0,0,0,263,157,1,0,0,0,263,159,1,0,0,0,263,161,1,0,0,
        0,263,163,1,0,0,0,263,164,1,0,0,0,263,165,1,0,0,0,263,166,1,0,0,
        0,263,168,1,0,0,0,263,170,1,0,0,0,263,174,1,0,0,0,263,185,1,0,0,
        0,263,194,1,0,0,0,263,196,1,0,0,0,263,198,1,0,0,0,263,203,1,0,0,
        0,263,208,1,0,0,0,263,217,1,0,0,0,263,221,1,0,0,0,263,225,1,0,0,
        0,263,227,1,0,0,0,263,229,1,0,0,0,263,231,1,0,0,0,263,233,1,0,0,
        0,263,235,1,0,0,0,263,236,1,0,0,0,263,238,1,0,0,0,263,249,1,0,0,
        0,263,258,1,0,0,0,263,259,1,0,0,0,263,261,1,0,0,0,263,262,1,0,0,
        0,264,11,1,0,0,0,265,270,3,52,26,0,266,267,5,68,0,0,267,269,3,14,
        7,0,268,266,1,0,0,0,269,272,1,0,0,0,270,268,1,0,0,0,270,271,1,0,
        0,0,271,13,1,0,0,0,272,270,1,0,0,0,273,276,3,42,21,0,274,276,3,52,
        26,0,275,273,1,0,0,0,275,274,1,0,0,0,276,15,1,0,0,0,277,278,7,4,
        0,0,278,17,1,0,0,0,279,284,5,78,0,0,280,281,5,68,0,0,281,283,5,78,
        0,0,282,280,1,0,0,0,283,286,1,0,0,0,284,282,1,0,0,0,284,285,1,0,
        0,0,285,19,1,0,0,0,286,284,1,0,0,0,287,289,5,57,0,0,288,287,1,0,
        0,0,288,289,1,0,0,0,289,290,1,0,0,0,290,293,5,71,0,0,291,293,5,72,
        0,0,292,288,1,0,0,0,292,291,1,0,0,0,293,21,1,0,0,0,294,299,3,52,
        26,0,295,296,5,68,0,0,296,298,3,52,26,0,297,295,1,0,0,0,298,301,
        1,0,0,0,299,297,1,0,0,0,299,300,1,0,0,0,300,23,1,0,0,0,301,299,1,
        0,0,0,302,303,5,46,0,0,303,304,5,63,0,0,304,305,3,52,26,0,305,25,
        1,0,0,0,306,313,3,28,14,0,307,309,5,68,0,0,308,310,3,28,14,0,309,
        308,1,0,0,0,309,310,1,0,0,0,310,312,1,0,0,0,311,307,1,0,0,0,312,
        315,1,0,0,0,313,311,1,0,0,0,313,314,1,0,0,0,314,27,1,0,0,0,315,313,
        1,0,0,0,316,319,3,52,26,0,317,318,5,70,0,0,318,320,3,52,26,0,319,
        317,1,0,0,0,319,320,1,0,0,0,320,332,1,0,0,0,321,332,3,30,15,0,322,
        332,3,32,16,0,323,324,5,78,0,0,324,325,5,66,0,0,325,326,5,33,0,0,
        326,332,5,67,0,0,327,332,5,54,0,0,328,329,5,32,0,0,329,330,5,63,
        0,0,330,332,3,16,8,0,331,316,1,0,0,0,331,321,1,0,0,0,331,322,1,0,
        0,0,331,323,1,0,0,0,331,327,1,0,0,0,331,328,1,0,0,0,332,29,1,0,0,
        0,333,338,5,73,0,0,334,335,5,64,0,0,335,336,3,22,11,0,336,337,5,
        65,0,0,337,339,1,0,0,0,338,334,1,0,0,0,338,339,1,0,0,0,339,31,1,
        0,0,0,340,341,5,75,0,0,341,342,5,64,0,0,342,345,3,52,26,0,343,344,
        5,68,0,0,344,346,3,52,26,0,345,343,1,0,0,0,345,346,1,0,0,0,346,347,
        1,0,0,0,347,348,5,65,0,0,348,33,1,0,0,0,349,354,3,36,18,0,350,351,
        5,68,0,0,351,353,3,36,18,0,352,350,1,0,0,0,353,356,1,0,0,0,354,352,
        1,0,0,0,354,355,1,0,0,0,355,35,1,0,0,0,356,354,1,0,0,0,357,370,3,
        44,22,0,358,359,5,70,0,0,359,360,5,64,0,0,360,365,3,38,19,0,361,
        362,5,68,0,0,362,364,3,38,19,0,363,361,1,0,0,0,364,367,1,0,0,0,365,
        363,1,0,0,0,365,366,1,0,0,0,366,368,1,0,0,0,367,365,1,0,0,0,368,
        369,5,65,0,0,369,371,1,0,0,0,370,358,1,0,0,0,370,371,1,0,0,0,371,
        384,1,0,0,0,372,373,5,78,0,0,373,374,5,66,0,0,374,375,5,33,0,0,375,
        384,5,67,0,0,376,384,5,54,0,0,377,378,5,32,0,0,378,379,5,63,0,0,
        379,384,3,16,8,0,380,384,3,30,15,0,381,384,3,32,16,0,382,384,5,72,
        0,0,383,357,1,0,0,0,383,372,1,0,0,0,383,376,1,0,0,0,383,377,1,0,
        0,0,383,380,1,0,0,0,383,381,1,0,0,0,383,382,1,0,0,0,384,37,1,0,0,
        0,385,386,7,5,0,0,386,387,5,63,0,0,387,396,3,16,8,0,388,389,5,78,
        0,0,389,390,5,63,0,0,390,391,3,52,26,0,391,392,5,68,0,0,392,393,
        3,52,26,0,393,396,1,0,0,0,394,396,3,52,26,0,395,385,1,0,0,0,395,
        388,1,0,0,0,395,394,1,0,0,0,396,39,1,0,0,0,397,398,5,64,0,0,398,
        403,3,52,26,0,399,400,5,68,0,0,400,402,3,42,21,0,401,399,1,0,0,0,
        402,405,1,0,0,0,403,401,1,0,0,0,403,404,1,0,0,0,404,406,1,0,0,0,
        405,403,1,0,0,0,406,407,5,65,0,0,407,41,1,0,0,0,408,409,7,6,0,0,
        409,410,5,63,0,0,410,411,3,52,26,0,411,43,1,0,0,0,412,413,5,78,0,
        0,413,414,5,66,0,0,414,415,3,22,11,0,415,416,5,67,0,0,416,429,1,
        0,0,0,417,418,5,78,0,0,418,419,5,64,0,0,419,422,3,52,26,0,420,421,
        5,68,0,0,421,423,3,52,26,0,422,420,1,0,0,0,422,423,1,0,0,0,423,424,
        1,0,0,0,424,425,5,65,0,0,425,429,1,0,0,0,426,429,5,76,0,0,427,429,
        5,78,0,0,428,412,1,0,0,0,428,417,1,0,0,0,428,426,1,0,0,0,428,427,
        1,0,0,0,429,45,1,0,0,0,430,435,3,44,22,0,431,432,5,68,0,0,432,434,
        3,44,22,0,433,431,1,0,0,0,434,437,1,0,0,0,435,433,1,0,0,0,435,436,
        1,0,0,0,436,47,1,0,0,0,437,435,1,0,0,0,438,441,3,52,26,0,439,440,
        5,70,0,0,440,442,3,52,26,0,441,439,1,0,0,0,441,442,1,0,0,0,442,49,
        1,0,0,0,443,444,5,78,0,0,444,445,5,66,0,0,445,450,3,48,24,0,446,
        447,5,68,0,0,447,449,3,48,24,0,448,446,1,0,0,0,449,452,1,0,0,0,450,
        448,1,0,0,0,450,451,1,0,0,0,451,453,1,0,0,0,452,450,1,0,0,0,453,
        462,5,67,0,0,454,455,5,64,0,0,455,458,3,52,26,0,456,457,5,68,0,0,
        457,459,3,52,26,0,458,456,1,0,0,0,458,459,1,0,0,0,459,460,1,0,0,
        0,460,461,5,65,0,0,461,463,1,0,0,0,462,454,1,0,0,0,462,463,1,0,0,
        0,463,477,1,0,0,0,464,465,5,78,0,0,465,466,5,64,0,0,466,469,3,52,
        26,0,467,468,5,68,0,0,468,470,3,52,26,0,469,467,1,0,0,0,469,470,
        1,0,0,0,470,471,1,0,0,0,471,472,5,65,0,0,472,477,1,0,0,0,473,474,
        5,78,0,0,474,475,5,70,0,0,475,477,3,52,26,0,476,443,1,0,0,0,476,
        464,1,0,0,0,476,473,1,0,0,0,477,51,1,0,0,0,478,479,6,26,-1,0,479,
        480,7,7,0,0,480,483,3,52,26,7,481,483,3,54,27,0,482,478,1,0,0,0,
        482,481,1,0,0,0,483,501,1,0,0,0,484,485,10,6,0,0,485,486,5,52,0,
        0,486,500,3,52,26,7,487,488,10,5,0,0,488,489,7,8,0,0,489,500,3,52,
        26,6,490,491,10,4,0,0,491,492,7,9,0,0,492,500,3,52,26,5,493,494,
        10,3,0,0,494,495,7,10,0,0,495,500,3,52,26,4,496,497,10,2,0,0,497,
        498,7,11,0,0,498,500,3,52,26,3,499,484,1,0,0,0,499,487,1,0,0,0,499,
        490,1,0,0,0,499,493,1,0,0,0,499,496,1,0,0,0,500,503,1,0,0,0,501,
        499,1,0,0,0,501,502,1,0,0,0,502,53,1,0,0,0,503,501,1,0,0,0,504,544,
        5,71,0,0,505,544,5,72,0,0,506,544,5,74,0,0,507,508,5,78,0,0,508,
        509,5,64,0,0,509,510,3,52,26,0,510,511,5,70,0,0,511,512,3,52,26,
        0,512,513,5,65,0,0,513,544,1,0,0,0,514,520,5,77,0,0,515,517,5,64,
        0,0,516,518,3,22,11,0,517,516,1,0,0,0,517,518,1,0,0,0,518,519,1,
        0,0,0,519,521,5,65,0,0,520,515,1,0,0,0,520,521,1,0,0,0,521,544,1,
        0,0,0,522,523,7,12,0,0,523,525,5,64,0,0,524,526,3,22,11,0,525,524,
        1,0,0,0,525,526,1,0,0,0,526,529,1,0,0,0,527,528,5,68,0,0,528,530,
        3,24,12,0,529,527,1,0,0,0,529,530,1,0,0,0,530,531,1,0,0,0,531,544,
        5,65,0,0,532,533,5,78,0,0,533,534,5,66,0,0,534,535,3,22,11,0,535,
        536,5,67,0,0,536,544,1,0,0,0,537,544,5,76,0,0,538,544,5,78,0,0,539,
        540,5,64,0,0,540,541,3,52,26,0,541,542,5,65,0,0,542,544,1,0,0,0,
        543,504,1,0,0,0,543,505,1,0,0,0,543,506,1,0,0,0,543,507,1,0,0,0,
        543,514,1,0,0,0,543,522,1,0,0,0,543,532,1,0,0,0,543,537,1,0,0,0,
        543,538,1,0,0,0,543,539,1,0,0,0,544,55,1,0,0,0,59,59,65,68,71,85,
        89,92,100,105,126,129,145,149,172,182,191,201,214,219,242,245,253,
        256,263,270,275,284,288,292,299,309,313,319,331,338,345,354,365,
        370,383,395,403,422,428,435,441,450,458,462,469,476,482,499,501,
        517,520,525,529,543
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
                     "'IOLIST'", "'IOL'", "'ALL'", "'DREAD'", "'OPEN'", 
                     "'CLOSE'", "'WRITE'", "'REMOVE'", "'RECORD'", "'SETERR'", 
                     "'RETRY'", "'PRECISION'", "'DEF'", "'FNEND'", "'FNERR'", 
                     "'END'", "'STOP'", "'SERIAL'", "'MKEYED'", "'AND'", 
                     "'OR'", "'^'", "'!'", "'*'", "'/'", "'+'", "'-'", "'<='", 
                     "'>='", "'<>'", "'<'", "'>'", "'='", "'('", "')'", 
                     "'['", "']'", "','", "';'", "':'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'@'" ]

    symbolicNames = [ "<INVALID>", "LET", "PRINT", "INPUT", "IF", "THEN", 
                      "ELSE", "ENDIF", "FI", "FOR", "TO", "STEP", "NEXT", 
                      "WHILE", "WEND", "REPEAT", "UNTIL", "SWITCH", "CASE", 
                      "DEFAULT", "BREAK", "SWEND", "GOTO", "GOSUB", "RETURN", 
                      "ON", "DIM", "READ", "DATA", "RESTORE", "EXITTO", 
                      "IOLIST", "IOL", "ALL", "DREAD", "OPEN", "CLOSE", 
                      "WRITE", "REMOVE", "RECORD", "SETERR", "RETRY", "PRECISION", 
                      "DEF", "FNEND", "FNERR", "END", "STOP", "SERIAL", 
                      "MKEYED", "AND", "OR", "POW", "BANG", "STAR", "SLASH", 
                      "PLUS", "MINUS", "LE", "GE", "NE", "LT", "GT", "EQ", 
                      "LPAREN", "RPAREN", "LBRACK", "RBRACK", "COMMA", "SEMI", 
                      "COLON", "NUMBER", "STRING", "MNEMONIC", "HEXSTRING", 
                      "AT", "FIELDREF", "FNNAME", "IDENT", "CONTINUATION", 
                      "REMARK", "NEWLINE", "WS" ]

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
    RULE_inputList = 17
    RULE_inputItem = 18
    RULE_verifyItem = 19
    RULE_ioOpts = 20
    RULE_ioOpt = 21
    RULE_lvalue = 22
    RULE_lvalueList = 23
    RULE_dimRange = 24
    RULE_dimItem = 25
    RULE_expr = 26
    RULE_primary = 27

    ruleNames =  [ "program", "line", "lineNumber", "label", "statementList", 
                   "statement", "createArgs", "createArg", "target", "paramList", 
                   "dataItem", "exprList", "fnEnd", "printList", "printItem", 
                   "mnemonic", "atPos", "inputList", "inputItem", "verifyItem", 
                   "ioOpts", "ioOpt", "lvalue", "lvalueList", "dimRange", 
                   "dimItem", "expr", "primary" ]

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
    IOLIST=31
    IOL=32
    ALL=33
    DREAD=34
    OPEN=35
    CLOSE=36
    WRITE=37
    REMOVE=38
    RECORD=39
    SETERR=40
    RETRY=41
    PRECISION=42
    DEF=43
    FNEND=44
    FNERR=45
    END=46
    STOP=47
    SERIAL=48
    MKEYED=49
    AND=50
    OR=51
    POW=52
    BANG=53
    STAR=54
    SLASH=55
    PLUS=56
    MINUS=57
    LE=58
    GE=59
    NE=60
    LT=61
    GT=62
    EQ=63
    LPAREN=64
    RPAREN=65
    LBRACK=66
    RBRACK=67
    COMMA=68
    SEMI=69
    COLON=70
    NUMBER=71
    STRING=72
    MNEMONIC=73
    HEXSTRING=74
    AT=75
    FIELDREF=76
    FNNAME=77
    IDENT=78
    CONTINUATION=79
    REMARK=80
    NEWLINE=81
    WS=82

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
            self.state = 59
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 1125337266123742) != 0) or ((((_la - 71)) & ~0x3f) == 0 and ((1 << (_la - 71)) & 1185) != 0):
                self.state = 56
                self.line()
                self.state = 61
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 62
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
            self.state = 65
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==71:
                self.state = 64
                self.lineNumber()


            self.state = 68
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 67
                self.label()


            self.state = 71
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1125337266123742) != 0) or _la==76 or _la==78:
                self.state = 70
                self.statementList()


            self.state = 73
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
            self.state = 75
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
            self.state = 77
            self.match(BBxParser.IDENT)
            self.state = 78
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
            self.state = 80
            self.statement()
            self.state = 85
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 81
                    self.match(BBxParser.SEMI)
                    self.state = 82
                    self.statement() 
                self.state = 87
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

            self.state = 89
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.state = 88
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
        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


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

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputFileStmt" ):
                return visitor.visitInputFileStmt(self)
            else:
                return visitor.visitChildren(self)


    class IolistStmtContext(StatementContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.StatementContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IOLIST(self):
            return self.getToken(BBxParser.IOLIST, 0)
        def printList(self):
            return self.getTypedRuleContext(BBxParser.PrintListContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIolistStmt" ):
                return visitor.visitIolistStmt(self)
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

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)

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

        def inputList(self):
            return self.getTypedRuleContext(BBxParser.InputListContext,0)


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
            self.state = 263
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
            if la_ == 1:
                localctx = BBxParser.AssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 92
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==1:
                    self.state = 91
                    self.match(BBxParser.LET)


                self.state = 94
                self.lvalue()
                self.state = 95
                self.match(BBxParser.EQ)
                self.state = 96
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BBxParser.PrintStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 98
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 100
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 140192084393985) != 0):
                    self.state = 99
                    self.printList()


                pass

            elif la_ == 3:
                localctx = BBxParser.PrintFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 102
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 103
                self.ioOpts()
                self.state = 105
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 140192084393985) != 0):
                    self.state = 104
                    self.printList()


                pass

            elif la_ == 4:
                localctx = BBxParser.WriteRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 107
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==37):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 108
                self.match(BBxParser.RECORD)
                self.state = 109
                self.ioOpts()
                self.state = 110
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BBxParser.InputStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 112
                self.match(BBxParser.INPUT)
                self.state = 113
                self.inputList()
                pass

            elif la_ == 6:
                localctx = BBxParser.InputFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 114
                self.match(BBxParser.INPUT)
                self.state = 115
                self.ioOpts()
                self.state = 116
                self.inputList()
                pass

            elif la_ == 7:
                localctx = BBxParser.IolistStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 118
                self.match(BBxParser.IOLIST)
                self.state = 119
                self.printList()
                pass

            elif la_ == 8:
                localctx = BBxParser.IfInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 120
                self.match(BBxParser.IF)
                self.state = 121
                self.expr(0)
                self.state = 122
                self.match(BBxParser.THEN)
                self.state = 123
                self.statementList()
                self.state = 126
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
                if la_ == 1:
                    self.state = 124
                    self.match(BBxParser.ELSE)
                    self.state = 125
                    self.statementList()


                self.state = 129
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 128
                    self.match(BBxParser.FI)


                pass

            elif la_ == 9:
                localctx = BBxParser.IfBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 131
                self.match(BBxParser.IF)
                self.state = 132
                self.expr(0)
                self.state = 133
                self.match(BBxParser.THEN)
                pass

            elif la_ == 10:
                localctx = BBxParser.ElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 135
                self.match(BBxParser.ELSE)
                pass

            elif la_ == 11:
                localctx = BBxParser.EndifStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 136
                _la = self._input.LA(1)
                if not(_la==7 or _la==8):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 12:
                localctx = BBxParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 137
                self.match(BBxParser.FOR)
                self.state = 138
                self.match(BBxParser.IDENT)
                self.state = 139
                self.match(BBxParser.EQ)
                self.state = 140
                self.expr(0)
                self.state = 141
                self.match(BBxParser.TO)
                self.state = 142
                self.expr(0)
                self.state = 145
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==11:
                    self.state = 143
                    self.match(BBxParser.STEP)
                    self.state = 144
                    self.expr(0)


                pass

            elif la_ == 13:
                localctx = BBxParser.NextStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 147
                self.match(BBxParser.NEXT)
                self.state = 149
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==78:
                    self.state = 148
                    self.match(BBxParser.IDENT)


                pass

            elif la_ == 14:
                localctx = BBxParser.WhileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 151
                self.match(BBxParser.WHILE)
                self.state = 152
                self.expr(0)
                pass

            elif la_ == 15:
                localctx = BBxParser.WendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 15)
                self.state = 153
                self.match(BBxParser.WEND)
                pass

            elif la_ == 16:
                localctx = BBxParser.RepeatStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 16)
                self.state = 154
                self.match(BBxParser.REPEAT)
                pass

            elif la_ == 17:
                localctx = BBxParser.UntilStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 17)
                self.state = 155
                self.match(BBxParser.UNTIL)
                self.state = 156
                self.expr(0)
                pass

            elif la_ == 18:
                localctx = BBxParser.SwitchStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 18)
                self.state = 157
                self.match(BBxParser.SWITCH)
                self.state = 158
                self.expr(0)
                pass

            elif la_ == 19:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 19)
                self.state = 159
                self.match(BBxParser.CASE)
                self.state = 160
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 20:
                localctx = BBxParser.CaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 20)
                self.state = 161
                self.match(BBxParser.CASE)
                self.state = 162
                self.expr(0)
                pass

            elif la_ == 21:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 21)
                self.state = 163
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 22:
                localctx = BBxParser.BreakStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 22)
                self.state = 164
                self.match(BBxParser.BREAK)
                pass

            elif la_ == 23:
                localctx = BBxParser.SwendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 23)
                self.state = 165
                self.match(BBxParser.SWEND)
                pass

            elif la_ == 24:
                localctx = BBxParser.GotoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 24)
                self.state = 166
                self.match(BBxParser.GOTO)
                self.state = 167
                self.target()
                pass

            elif la_ == 25:
                localctx = BBxParser.GosubStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 25)
                self.state = 168
                self.match(BBxParser.GOSUB)
                self.state = 169
                self.target()
                pass

            elif la_ == 26:
                localctx = BBxParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 26)
                self.state = 170
                self.match(BBxParser.RETURN)
                self.state = 172
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 50)) & ~0x3f) == 0 and ((1 << (_la - 50)) & 492847305) != 0):
                    self.state = 171
                    self.expr(0)


                pass

            elif la_ == 27:
                localctx = BBxParser.OnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 27)
                self.state = 174
                self.match(BBxParser.ON)
                self.state = 175
                self.expr(0)
                self.state = 176
                _la = self._input.LA(1)
                if not(_la==22 or _la==23):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 177
                self.target()
                self.state = 182
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==68:
                    self.state = 178
                    self.match(BBxParser.COMMA)
                    self.state = 179
                    self.target()
                    self.state = 184
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 28:
                localctx = BBxParser.DimStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 28)
                self.state = 185
                self.match(BBxParser.DIM)
                self.state = 186
                self.dimItem()
                self.state = 191
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==68:
                    self.state = 187
                    self.match(BBxParser.COMMA)
                    self.state = 188
                    self.dimItem()
                    self.state = 193
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 29:
                localctx = BBxParser.ReadDataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 29)
                self.state = 194
                _la = self._input.LA(1)
                if not(_la==27 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 195
                self.inputList()
                pass

            elif la_ == 30:
                localctx = BBxParser.ExittoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 30)
                self.state = 196
                self.match(BBxParser.EXITTO)
                self.state = 197
                self.target()
                pass

            elif la_ == 31:
                localctx = BBxParser.ReadFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 31)
                self.state = 198
                self.match(BBxParser.READ)
                self.state = 199
                self.ioOpts()
                self.state = 201
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 100055562321921) != 0):
                    self.state = 200
                    self.inputList()


                pass

            elif la_ == 32:
                localctx = BBxParser.ReadRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 32)
                self.state = 203
                self.match(BBxParser.READ)
                self.state = 204
                self.match(BBxParser.RECORD)
                self.state = 205
                self.ioOpts()
                self.state = 206
                self.lvalue()
                pass

            elif la_ == 33:
                localctx = BBxParser.DataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 33)
                self.state = 208
                self.match(BBxParser.DATA)
                self.state = 209
                self.dataItem()
                self.state = 214
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==68:
                    self.state = 210
                    self.match(BBxParser.COMMA)
                    self.state = 211
                    self.dataItem()
                    self.state = 216
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 34:
                localctx = BBxParser.RestoreStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 34)
                self.state = 217
                self.match(BBxParser.RESTORE)
                self.state = 219
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==71 or _la==78:
                    self.state = 218
                    self.target()


                pass

            elif la_ == 35:
                localctx = BBxParser.OpenStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 35)
                self.state = 221
                self.match(BBxParser.OPEN)
                self.state = 222
                self.ioOpts()
                self.state = 223
                self.expr(0)
                pass

            elif la_ == 36:
                localctx = BBxParser.SerialStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 36)
                self.state = 225
                self.match(BBxParser.SERIAL)
                self.state = 226
                self.createArgs()
                pass

            elif la_ == 37:
                localctx = BBxParser.MkeyedStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 37)
                self.state = 227
                self.match(BBxParser.MKEYED)
                self.state = 228
                self.createArgs()
                pass

            elif la_ == 38:
                localctx = BBxParser.CloseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 38)
                self.state = 229
                self.match(BBxParser.CLOSE)
                self.state = 230
                self.ioOpts()
                pass

            elif la_ == 39:
                localctx = BBxParser.RemoveStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 39)
                self.state = 231
                self.match(BBxParser.REMOVE)
                self.state = 232
                self.ioOpts()
                pass

            elif la_ == 40:
                localctx = BBxParser.SeterrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 40)
                self.state = 233
                self.match(BBxParser.SETERR)
                self.state = 234
                self.target()
                pass

            elif la_ == 41:
                localctx = BBxParser.RetryStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 41)
                self.state = 235
                self.match(BBxParser.RETRY)
                pass

            elif la_ == 42:
                localctx = BBxParser.PrecisionStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 42)
                self.state = 236
                self.match(BBxParser.PRECISION)
                self.state = 237
                self.expr(0)
                pass

            elif la_ == 43:
                localctx = BBxParser.DefInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 43)
                self.state = 238
                self.match(BBxParser.DEF)
                self.state = 239
                self.match(BBxParser.FNNAME)
                self.state = 245
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64:
                    self.state = 240
                    self.match(BBxParser.LPAREN)
                    self.state = 242
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==78:
                        self.state = 241
                        self.paramList()


                    self.state = 244
                    self.match(BBxParser.RPAREN)


                self.state = 247
                self.match(BBxParser.EQ)
                self.state = 248
                self.expr(0)
                pass

            elif la_ == 44:
                localctx = BBxParser.DefBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 44)
                self.state = 249
                self.match(BBxParser.DEF)
                self.state = 250
                self.match(BBxParser.FNNAME)
                self.state = 256
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64:
                    self.state = 251
                    self.match(BBxParser.LPAREN)
                    self.state = 253
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==78:
                        self.state = 252
                        self.paramList()


                    self.state = 255
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 45:
                localctx = BBxParser.FnendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 45)
                self.state = 258
                self.match(BBxParser.FNEND)
                pass

            elif la_ == 46:
                localctx = BBxParser.FnerrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 46)
                self.state = 259
                self.match(BBxParser.FNERR)
                self.state = 260
                self.expr(0)
                pass

            elif la_ == 47:
                localctx = BBxParser.EndStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 47)
                self.state = 261
                self.match(BBxParser.END)
                pass

            elif la_ == 48:
                localctx = BBxParser.StopStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 48)
                self.state = 262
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
            self.state = 265
            self.expr(0)
            self.state = 270
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 266
                self.match(BBxParser.COMMA)
                self.state = 267
                self.createArg()
                self.state = 272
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
            self.state = 275
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 273
                self.ioOpt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 274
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
            self.state = 277
            _la = self._input.LA(1)
            if not(_la==71 or _la==78):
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
            self.state = 279
            self.match(BBxParser.IDENT)
            self.state = 284
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 280
                self.match(BBxParser.COMMA)
                self.state = 281
                self.match(BBxParser.IDENT)
                self.state = 286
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
            self.state = 292
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [57, 71]:
                self.enterOuterAlt(localctx, 1)
                self.state = 288
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==57:
                    self.state = 287
                    self.match(BBxParser.MINUS)


                self.state = 290
                self.match(BBxParser.NUMBER)
                pass
            elif token in [72]:
                self.enterOuterAlt(localctx, 2)
                self.state = 291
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
            self.state = 294
            self.expr(0)
            self.state = 299
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,29,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 295
                    self.match(BBxParser.COMMA)
                    self.state = 296
                    self.expr(0) 
                self.state = 301
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,29,self._ctx)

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
            self.state = 302
            self.match(BBxParser.END)
            self.state = 303
            self.match(BBxParser.EQ)
            self.state = 304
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
            self.state = 306
            self.printItem()
            self.state = 313
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 307
                self.match(BBxParser.COMMA)
                self.state = 309
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 32)) & ~0x3f) == 0 and ((1 << (_la - 32)) & 140192084393985) != 0):
                    self.state = 308
                    self.printItem()


                self.state = 315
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


        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)

        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)

        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)

        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)

        def IOL(self):
            return self.getToken(BBxParser.IOL, 0)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)

        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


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
            self.state = 331
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 316
                self.expr(0)
                self.state = 319
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==70:
                    self.state = 317
                    self.match(BBxParser.COLON)
                    self.state = 318
                    self.expr(0)


                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 321
                self.mnemonic()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 322
                self.atPos()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 323
                self.match(BBxParser.IDENT)
                self.state = 324
                self.match(BBxParser.LBRACK)
                self.state = 325
                self.match(BBxParser.ALL)
                self.state = 326
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 327
                self.match(BBxParser.STAR)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 328
                self.match(BBxParser.IOL)
                self.state = 329
                self.match(BBxParser.EQ)
                self.state = 330
                self.target()
                pass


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
            self.state = 333
            self.match(BBxParser.MNEMONIC)
            self.state = 338
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==64:
                self.state = 334
                self.match(BBxParser.LPAREN)
                self.state = 335
                self.exprList()
                self.state = 336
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
            self.state = 340
            self.match(BBxParser.AT)
            self.state = 341
            self.match(BBxParser.LPAREN)
            self.state = 342
            self.expr(0)
            self.state = 345
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==68:
                self.state = 343
                self.match(BBxParser.COMMA)
                self.state = 344
                self.expr(0)


            self.state = 347
            self.match(BBxParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InputListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def inputItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.InputItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.InputItemContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def getRuleIndex(self):
            return BBxParser.RULE_inputList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInputList" ):
                return visitor.visitInputList(self)
            else:
                return visitor.visitChildren(self)




    def inputList(self):

        localctx = BBxParser.InputListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_inputList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 349
            self.inputItem()
            self.state = 354
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 350
                self.match(BBxParser.COMMA)
                self.state = 351
                self.inputItem()
                self.state = 356
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InputItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_inputItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class InVarContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def lvalue(self):
            return self.getTypedRuleContext(BBxParser.LvalueContext,0)

        def COLON(self):
            return self.getToken(BBxParser.COLON, 0)
        def LPAREN(self):
            return self.getToken(BBxParser.LPAREN, 0)
        def verifyItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.VerifyItemContext)
            else:
                return self.getTypedRuleContext(BBxParser.VerifyItemContext,i)

        def RPAREN(self):
            return self.getToken(BBxParser.RPAREN, 0)
        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(BBxParser.COMMA)
            else:
                return self.getToken(BBxParser.COMMA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInVar" ):
                return visitor.visitInVar(self)
            else:
                return visitor.visitChildren(self)


    class InAllContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def LBRACK(self):
            return self.getToken(BBxParser.LBRACK, 0)
        def ALL(self):
            return self.getToken(BBxParser.ALL, 0)
        def RBRACK(self):
            return self.getToken(BBxParser.RBRACK, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInAll" ):
                return visitor.visitInAll(self)
            else:
                return visitor.visitChildren(self)


    class InSkipContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self):
            return self.getToken(BBxParser.STAR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInSkip" ):
                return visitor.visitInSkip(self)
            else:
                return visitor.visitChildren(self)


    class InIolContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IOL(self):
            return self.getToken(BBxParser.IOL, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInIol" ):
                return visitor.visitInIol(self)
            else:
                return visitor.visitChildren(self)


    class InMnemonicContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def mnemonic(self):
            return self.getTypedRuleContext(BBxParser.MnemonicContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInMnemonic" ):
                return visitor.visitInMnemonic(self)
            else:
                return visitor.visitChildren(self)


    class InAtContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def atPos(self):
            return self.getTypedRuleContext(BBxParser.AtPosContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInAt" ):
                return visitor.visitInAt(self)
            else:
                return visitor.visitChildren(self)


    class InTextContext(InputItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.InputItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInText" ):
                return visitor.visitInText(self)
            else:
                return visitor.visitChildren(self)



    def inputItem(self):

        localctx = BBxParser.InputItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_inputItem)
        self._la = 0 # Token type
        try:
            self.state = 383
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                localctx = BBxParser.InVarContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 357
                self.lvalue()
                self.state = 370
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==70:
                    self.state = 358
                    self.match(BBxParser.COLON)
                    self.state = 359
                    self.match(BBxParser.LPAREN)
                    self.state = 360
                    self.verifyItem()
                    self.state = 365
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==68:
                        self.state = 361
                        self.match(BBxParser.COMMA)
                        self.state = 362
                        self.verifyItem()
                        self.state = 367
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)

                    self.state = 368
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.InAllContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 372
                self.match(BBxParser.IDENT)
                self.state = 373
                self.match(BBxParser.LBRACK)
                self.state = 374
                self.match(BBxParser.ALL)
                self.state = 375
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 3:
                localctx = BBxParser.InSkipContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 376
                self.match(BBxParser.STAR)
                pass

            elif la_ == 4:
                localctx = BBxParser.InIolContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 377
                self.match(BBxParser.IOL)
                self.state = 378
                self.match(BBxParser.EQ)
                self.state = 379
                self.target()
                pass

            elif la_ == 5:
                localctx = BBxParser.InMnemonicContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 380
                self.mnemonic()
                pass

            elif la_ == 6:
                localctx = BBxParser.InAtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 381
                self.atPos()
                pass

            elif la_ == 7:
                localctx = BBxParser.InTextContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 382
                self.match(BBxParser.STRING)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VerifyItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BBxParser.RULE_verifyItem

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class VerifyMatchContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def target(self):
            return self.getTypedRuleContext(BBxParser.TargetContext,0)

        def STRING(self):
            return self.getToken(BBxParser.STRING, 0)
        def HEXSTRING(self):
            return self.getToken(BBxParser.HEXSTRING, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyMatch" ):
                return visitor.visitVerifyMatch(self)
            else:
                return visitor.visitChildren(self)


    class VerifyLenContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(BBxParser.IDENT, 0)
        def EQ(self):
            return self.getToken(BBxParser.EQ, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BBxParser.ExprContext)
            else:
                return self.getTypedRuleContext(BBxParser.ExprContext,i)

        def COMMA(self):
            return self.getToken(BBxParser.COMMA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyLen" ):
                return visitor.visitVerifyLen(self)
            else:
                return visitor.visitChildren(self)


    class VerifyRangeContext(VerifyItemContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BBxParser.VerifyItemContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(BBxParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerifyRange" ):
                return visitor.visitVerifyRange(self)
            else:
                return visitor.visitChildren(self)



    def verifyItem(self):

        localctx = BBxParser.VerifyItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_verifyItem)
        self._la = 0 # Token type
        try:
            self.state = 395
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                localctx = BBxParser.VerifyMatchContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 385
                _la = self._input.LA(1)
                if not(_la==72 or _la==74):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 386
                self.match(BBxParser.EQ)
                self.state = 387
                self.target()
                pass

            elif la_ == 2:
                localctx = BBxParser.VerifyLenContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 388
                self.match(BBxParser.IDENT)
                self.state = 389
                self.match(BBxParser.EQ)
                self.state = 390
                self.expr(0)
                self.state = 391
                self.match(BBxParser.COMMA)
                self.state = 392
                self.expr(0)
                pass

            elif la_ == 3:
                localctx = BBxParser.VerifyRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 394
                self.expr(0)
                pass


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
        self.enterRule(localctx, 40, self.RULE_ioOpts)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 397
            self.match(BBxParser.LPAREN)
            self.state = 398
            self.expr(0)
            self.state = 403
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 399
                self.match(BBxParser.COMMA)
                self.state = 400
                self.ioOpt()
                self.state = 405
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 406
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
        self.enterRule(localctx, 42, self.RULE_ioOpt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 408
            _la = self._input.LA(1)
            if not(_la==46 or _la==78):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 409
            self.match(BBxParser.EQ)
            self.state = 410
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
        self.enterRule(localctx, 44, self.RULE_lvalue)
        self._la = 0 # Token type
        try:
            self.state = 428
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                localctx = BBxParser.ArrayLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 412
                self.match(BBxParser.IDENT)
                self.state = 413
                self.match(BBxParser.LBRACK)
                self.state = 414
                self.exprList()
                self.state = 415
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.SubstrLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 417
                self.match(BBxParser.IDENT)
                self.state = 418
                self.match(BBxParser.LPAREN)
                self.state = 419
                self.expr(0)
                self.state = 422
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==68:
                    self.state = 420
                    self.match(BBxParser.COMMA)
                    self.state = 421
                    self.expr(0)


                self.state = 424
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.FieldLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 426
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 4:
                localctx = BBxParser.VarLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 427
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
        self.enterRule(localctx, 46, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.lvalue()
            self.state = 435
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==68:
                self.state = 431
                self.match(BBxParser.COMMA)
                self.state = 432
                self.lvalue()
                self.state = 437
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
        self.enterRule(localctx, 48, self.RULE_dimRange)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 438
            self.expr(0)
            self.state = 441
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==70:
                self.state = 439
                self.match(BBxParser.COLON)
                self.state = 440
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
        self.enterRule(localctx, 50, self.RULE_dimItem)
        self._la = 0 # Token type
        try:
            self.state = 476
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,50,self._ctx)
            if la_ == 1:
                localctx = BBxParser.DimArrayContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 443
                self.match(BBxParser.IDENT)
                self.state = 444
                self.match(BBxParser.LBRACK)
                self.state = 445
                self.dimRange()
                self.state = 450
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==68:
                    self.state = 446
                    self.match(BBxParser.COMMA)
                    self.state = 447
                    self.dimRange()
                    self.state = 452
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 453
                self.match(BBxParser.RBRACK)
                self.state = 462
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64:
                    self.state = 454
                    self.match(BBxParser.LPAREN)
                    self.state = 455
                    self.expr(0)
                    self.state = 458
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==68:
                        self.state = 456
                        self.match(BBxParser.COMMA)
                        self.state = 457
                        self.expr(0)


                    self.state = 460
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.DimStringContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 464
                self.match(BBxParser.IDENT)
                self.state = 465
                self.match(BBxParser.LPAREN)
                self.state = 466
                self.expr(0)
                self.state = 469
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==68:
                    self.state = 467
                    self.match(BBxParser.COMMA)
                    self.state = 468
                    self.expr(0)


                self.state = 471
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.DimTemplateContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 473
                self.match(BBxParser.IDENT)
                self.state = 474
                self.match(BBxParser.COLON)
                self.state = 475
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
        _startState = 52
        self.enterRecursionRule(localctx, 52, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 482
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53, 56, 57]:
                localctx = BBxParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 479
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 225179981368524800) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 480
                self.expr(7)
                pass
            elif token in [50, 64, 71, 72, 74, 76, 77, 78]:
                localctx = BBxParser.PrimaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 481
                self.primary()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 501
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,53,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 499
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
                    if la_ == 1:
                        localctx = BBxParser.PowExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 484
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 485
                        self.match(BBxParser.POW)
                        self.state = 486
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = BBxParser.MulExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 487
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 488
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==54 or _la==55):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 489
                        self.expr(6)
                        pass

                    elif la_ == 3:
                        localctx = BBxParser.AddExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 490
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 491
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==56 or _la==57):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 492
                        self.expr(5)
                        pass

                    elif la_ == 4:
                        localctx = BBxParser.CmpExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 493
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 494
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & -288230376151711744) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 495
                        self.expr(4)
                        pass

                    elif la_ == 5:
                        localctx = BBxParser.LogicExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 496
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 497
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==50 or _la==51):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 498
                        self.expr(3)
                        pass

             
                self.state = 503
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,53,self._ctx)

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
        self.enterRule(localctx, 54, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 543
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,58,self._ctx)
            if la_ == 1:
                localctx = BBxParser.NumberLitContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 504
                self.match(BBxParser.NUMBER)
                pass

            elif la_ == 2:
                localctx = BBxParser.StringLitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 505
                self.match(BBxParser.STRING)
                pass

            elif la_ == 3:
                localctx = BBxParser.HexLitContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 506
                self.match(BBxParser.HEXSTRING)
                pass

            elif la_ == 4:
                localctx = BBxParser.MaskCallContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 507
                self.match(BBxParser.IDENT)
                self.state = 508
                self.match(BBxParser.LPAREN)
                self.state = 509
                self.expr(0)
                self.state = 510
                self.match(BBxParser.COLON)
                self.state = 511
                self.expr(0)
                self.state = 512
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 5:
                localctx = BBxParser.UserFnCallContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 514
                self.match(BBxParser.FNNAME)
                self.state = 520
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
                if la_ == 1:
                    self.state = 515
                    self.match(BBxParser.LPAREN)
                    self.state = 517
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if ((((_la - 50)) & ~0x3f) == 0 and ((1 << (_la - 50)) & 492847305) != 0):
                        self.state = 516
                        self.exprList()


                    self.state = 519
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 6:
                localctx = BBxParser.CallOrSubstrContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 522
                _la = self._input.LA(1)
                if not(_la==50 or _la==78):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 523
                self.match(BBxParser.LPAREN)
                self.state = 525
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 50)) & ~0x3f) == 0 and ((1 << (_la - 50)) & 492847305) != 0):
                    self.state = 524
                    self.exprList()


                self.state = 529
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==68:
                    self.state = 527
                    self.match(BBxParser.COMMA)
                    self.state = 528
                    self.fnEnd()


                self.state = 531
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 7:
                localctx = BBxParser.ArrayElemContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 532
                self.match(BBxParser.IDENT)
                self.state = 533
                self.match(BBxParser.LBRACK)
                self.state = 534
                self.exprList()
                self.state = 535
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 8:
                localctx = BBxParser.FieldRefContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 537
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 9:
                localctx = BBxParser.VariableContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 538
                self.match(BBxParser.IDENT)
                pass

            elif la_ == 10:
                localctx = BBxParser.ParensContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 539
                self.match(BBxParser.LPAREN)
                self.state = 540
                self.expr(0)
                self.state = 541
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
        self._predicates[26] = self.expr_sempred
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
         




