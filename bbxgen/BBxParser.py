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
        4,1,76,483,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,1,0,5,0,52,8,0,10,0,
        12,0,55,9,0,1,0,1,0,1,1,3,1,60,8,1,1,1,3,1,63,8,1,1,1,3,1,66,8,1,
        1,1,1,1,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,4,5,4,78,8,4,10,4,12,4,81,
        9,4,1,4,3,4,84,8,4,1,5,3,5,87,8,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,95,
        8,5,1,5,1,5,1,5,3,5,100,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        5,5,111,8,5,10,5,12,5,114,9,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,3,5,127,8,5,1,5,3,5,130,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,146,8,5,1,5,1,5,3,5,150,8,5,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,1,5,1,5,3,5,173,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,181,8,
        5,10,5,12,5,184,9,5,1,5,1,5,1,5,1,5,5,5,190,8,5,10,5,12,5,193,9,
        5,1,5,1,5,1,5,1,5,1,5,3,5,200,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,5,5,211,8,5,10,5,12,5,214,9,5,1,5,1,5,3,5,218,8,5,1,5,1,5,
        1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,
        1,5,1,5,1,5,3,5,241,8,5,1,5,3,5,244,8,5,1,5,1,5,1,5,1,5,1,5,1,5,
        3,5,252,8,5,1,5,3,5,255,8,5,1,5,1,5,1,5,3,5,260,8,5,1,6,1,6,1,6,
        5,6,265,8,6,10,6,12,6,268,9,6,1,7,1,7,3,7,272,8,7,1,8,1,8,1,9,1,
        9,1,9,5,9,279,8,9,10,9,12,9,282,9,9,1,10,3,10,285,8,10,1,10,1,10,
        3,10,289,8,10,1,11,1,11,1,11,5,11,294,8,11,10,11,12,11,297,9,11,
        1,12,1,12,1,12,3,12,302,8,12,5,12,304,8,12,10,12,12,12,307,9,12,
        1,13,1,13,1,13,3,13,312,8,13,1,13,1,13,3,13,316,8,13,1,14,1,14,1,
        14,1,14,1,14,3,14,323,8,14,1,15,1,15,1,15,1,15,1,15,3,15,330,8,15,
        1,15,1,15,1,16,1,16,1,16,3,16,337,8,16,1,17,1,17,1,17,1,17,5,17,
        343,8,17,10,17,12,17,346,9,17,1,17,1,17,1,18,1,18,1,18,1,18,1,19,
        1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,1,19,3,19,364,8,19,1,19,
        1,19,1,19,1,19,3,19,370,8,19,1,20,1,20,1,20,5,20,375,8,20,10,20,
        12,20,378,9,20,1,21,1,21,1,21,3,21,383,8,21,1,22,1,22,1,22,1,22,
        1,22,5,22,390,8,22,10,22,12,22,393,9,22,1,22,1,22,1,22,1,22,1,22,
        3,22,400,8,22,1,22,1,22,3,22,404,8,22,1,22,1,22,1,22,1,22,1,22,3,
        22,411,8,22,1,22,1,22,1,22,1,22,1,22,3,22,418,8,22,1,23,1,23,1,23,
        1,23,3,23,424,8,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,
        1,23,1,23,1,23,1,23,1,23,1,23,5,23,441,8,23,10,23,12,23,444,9,23,
        1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,
        3,24,459,8,24,1,24,3,24,462,8,24,1,24,1,24,1,24,3,24,467,8,24,1,
        24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,481,
        8,24,1,24,0,1,46,25,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,
        34,36,38,40,42,44,46,48,0,10,2,0,2,2,32,32,1,0,7,8,1,0,22,23,2,0,
        65,65,72,72,2,0,40,40,72,72,2,0,47,47,50,51,1,0,48,49,1,0,50,51,
        1,0,52,57,1,0,44,45,571,0,53,1,0,0,0,2,59,1,0,0,0,4,69,1,0,0,0,6,
        71,1,0,0,0,8,74,1,0,0,0,10,259,1,0,0,0,12,261,1,0,0,0,14,271,1,0,
        0,0,16,273,1,0,0,0,18,275,1,0,0,0,20,288,1,0,0,0,22,290,1,0,0,0,
        24,298,1,0,0,0,26,315,1,0,0,0,28,317,1,0,0,0,30,324,1,0,0,0,32,336,
        1,0,0,0,34,338,1,0,0,0,36,349,1,0,0,0,38,369,1,0,0,0,40,371,1,0,
        0,0,42,379,1,0,0,0,44,417,1,0,0,0,46,423,1,0,0,0,48,480,1,0,0,0,
        50,52,3,2,1,0,51,50,1,0,0,0,52,55,1,0,0,0,53,51,1,0,0,0,53,54,1,
        0,0,0,54,56,1,0,0,0,55,53,1,0,0,0,56,57,5,0,0,1,57,1,1,0,0,0,58,
        60,3,4,2,0,59,58,1,0,0,0,59,60,1,0,0,0,60,62,1,0,0,0,61,63,3,6,3,
        0,62,61,1,0,0,0,62,63,1,0,0,0,63,65,1,0,0,0,64,66,3,8,4,0,65,64,
        1,0,0,0,65,66,1,0,0,0,66,67,1,0,0,0,67,68,5,75,0,0,68,3,1,0,0,0,
        69,70,5,65,0,0,70,5,1,0,0,0,71,72,5,72,0,0,72,73,5,64,0,0,73,7,1,
        0,0,0,74,79,3,10,5,0,75,76,5,63,0,0,76,78,3,10,5,0,77,75,1,0,0,0,
        78,81,1,0,0,0,79,77,1,0,0,0,79,80,1,0,0,0,80,83,1,0,0,0,81,79,1,
        0,0,0,82,84,5,63,0,0,83,82,1,0,0,0,83,84,1,0,0,0,84,9,1,0,0,0,85,
        87,5,1,0,0,86,85,1,0,0,0,86,87,1,0,0,0,87,88,1,0,0,0,88,89,3,38,
        19,0,89,90,5,57,0,0,90,91,3,46,23,0,91,260,1,0,0,0,92,94,7,0,0,0,
        93,95,3,24,12,0,94,93,1,0,0,0,94,95,1,0,0,0,95,260,1,0,0,0,96,97,
        7,0,0,0,97,99,3,34,17,0,98,100,3,24,12,0,99,98,1,0,0,0,99,100,1,
        0,0,0,100,260,1,0,0,0,101,102,7,0,0,0,102,103,5,34,0,0,103,104,3,
        34,17,0,104,105,3,46,23,0,105,260,1,0,0,0,106,112,5,3,0,0,107,108,
        3,32,16,0,108,109,5,62,0,0,109,111,1,0,0,0,110,107,1,0,0,0,111,114,
        1,0,0,0,112,110,1,0,0,0,112,113,1,0,0,0,113,115,1,0,0,0,114,112,
        1,0,0,0,115,260,3,40,20,0,116,117,5,3,0,0,117,118,3,34,17,0,118,
        119,3,40,20,0,119,260,1,0,0,0,120,121,5,4,0,0,121,122,3,46,23,0,
        122,123,5,5,0,0,123,126,3,8,4,0,124,125,5,6,0,0,125,127,3,8,4,0,
        126,124,1,0,0,0,126,127,1,0,0,0,127,129,1,0,0,0,128,130,5,8,0,0,
        129,128,1,0,0,0,129,130,1,0,0,0,130,260,1,0,0,0,131,132,5,4,0,0,
        132,133,3,46,23,0,133,134,5,5,0,0,134,260,1,0,0,0,135,260,5,6,0,
        0,136,260,7,1,0,0,137,138,5,9,0,0,138,139,5,72,0,0,139,140,5,57,
        0,0,140,141,3,46,23,0,141,142,5,10,0,0,142,145,3,46,23,0,143,144,
        5,11,0,0,144,146,3,46,23,0,145,143,1,0,0,0,145,146,1,0,0,0,146,260,
        1,0,0,0,147,149,5,12,0,0,148,150,5,72,0,0,149,148,1,0,0,0,149,150,
        1,0,0,0,150,260,1,0,0,0,151,152,5,13,0,0,152,260,3,46,23,0,153,260,
        5,14,0,0,154,260,5,15,0,0,155,156,5,16,0,0,156,260,3,46,23,0,157,
        158,5,17,0,0,158,260,3,46,23,0,159,160,5,18,0,0,160,260,5,19,0,0,
        161,162,5,18,0,0,162,260,3,46,23,0,163,260,5,19,0,0,164,260,5,20,
        0,0,165,260,5,21,0,0,166,167,5,22,0,0,167,260,3,16,8,0,168,169,5,
        23,0,0,169,260,3,16,8,0,170,172,5,24,0,0,171,173,3,46,23,0,172,171,
        1,0,0,0,172,173,1,0,0,0,173,260,1,0,0,0,174,175,5,25,0,0,175,176,
        3,46,23,0,176,177,7,2,0,0,177,182,3,16,8,0,178,179,5,62,0,0,179,
        181,3,16,8,0,180,178,1,0,0,0,181,184,1,0,0,0,182,180,1,0,0,0,182,
        183,1,0,0,0,183,260,1,0,0,0,184,182,1,0,0,0,185,186,5,26,0,0,186,
        191,3,44,22,0,187,188,5,62,0,0,188,190,3,44,22,0,189,187,1,0,0,0,
        190,193,1,0,0,0,191,189,1,0,0,0,191,192,1,0,0,0,192,260,1,0,0,0,
        193,191,1,0,0,0,194,195,5,27,0,0,195,260,3,40,20,0,196,197,5,27,
        0,0,197,199,3,34,17,0,198,200,3,40,20,0,199,198,1,0,0,0,199,200,
        1,0,0,0,200,260,1,0,0,0,201,202,5,27,0,0,202,203,5,34,0,0,203,204,
        3,34,17,0,204,205,3,38,19,0,205,260,1,0,0,0,206,207,5,28,0,0,207,
        212,3,20,10,0,208,209,5,62,0,0,209,211,3,20,10,0,210,208,1,0,0,0,
        211,214,1,0,0,0,212,210,1,0,0,0,212,213,1,0,0,0,213,260,1,0,0,0,
        214,212,1,0,0,0,215,217,5,29,0,0,216,218,3,16,8,0,217,216,1,0,0,
        0,217,218,1,0,0,0,218,260,1,0,0,0,219,220,5,30,0,0,220,221,3,34,
        17,0,221,222,3,46,23,0,222,260,1,0,0,0,223,224,5,42,0,0,224,260,
        3,12,6,0,225,226,5,43,0,0,226,260,3,12,6,0,227,228,5,31,0,0,228,
        260,3,34,17,0,229,230,5,33,0,0,230,260,3,34,17,0,231,232,5,35,0,
        0,232,260,3,16,8,0,233,260,5,36,0,0,234,235,5,37,0,0,235,260,3,46,
        23,0,236,237,5,38,0,0,237,243,5,71,0,0,238,240,5,58,0,0,239,241,
        3,18,9,0,240,239,1,0,0,0,240,241,1,0,0,0,241,242,1,0,0,0,242,244,
        5,59,0,0,243,238,1,0,0,0,243,244,1,0,0,0,244,245,1,0,0,0,245,246,
        5,57,0,0,246,260,3,46,23,0,247,248,5,38,0,0,248,254,5,71,0,0,249,
        251,5,58,0,0,250,252,3,18,9,0,251,250,1,0,0,0,251,252,1,0,0,0,252,
        253,1,0,0,0,253,255,5,59,0,0,254,249,1,0,0,0,254,255,1,0,0,0,255,
        260,1,0,0,0,256,260,5,39,0,0,257,260,5,40,0,0,258,260,5,41,0,0,259,
        86,1,0,0,0,259,92,1,0,0,0,259,96,1,0,0,0,259,101,1,0,0,0,259,106,
        1,0,0,0,259,116,1,0,0,0,259,120,1,0,0,0,259,131,1,0,0,0,259,135,
        1,0,0,0,259,136,1,0,0,0,259,137,1,0,0,0,259,147,1,0,0,0,259,151,
        1,0,0,0,259,153,1,0,0,0,259,154,1,0,0,0,259,155,1,0,0,0,259,157,
        1,0,0,0,259,159,1,0,0,0,259,161,1,0,0,0,259,163,1,0,0,0,259,164,
        1,0,0,0,259,165,1,0,0,0,259,166,1,0,0,0,259,168,1,0,0,0,259,170,
        1,0,0,0,259,174,1,0,0,0,259,185,1,0,0,0,259,194,1,0,0,0,259,196,
        1,0,0,0,259,201,1,0,0,0,259,206,1,0,0,0,259,215,1,0,0,0,259,219,
        1,0,0,0,259,223,1,0,0,0,259,225,1,0,0,0,259,227,1,0,0,0,259,229,
        1,0,0,0,259,231,1,0,0,0,259,233,1,0,0,0,259,234,1,0,0,0,259,236,
        1,0,0,0,259,247,1,0,0,0,259,256,1,0,0,0,259,257,1,0,0,0,259,258,
        1,0,0,0,260,11,1,0,0,0,261,266,3,46,23,0,262,263,5,62,0,0,263,265,
        3,14,7,0,264,262,1,0,0,0,265,268,1,0,0,0,266,264,1,0,0,0,266,267,
        1,0,0,0,267,13,1,0,0,0,268,266,1,0,0,0,269,272,3,36,18,0,270,272,
        3,46,23,0,271,269,1,0,0,0,271,270,1,0,0,0,272,15,1,0,0,0,273,274,
        7,3,0,0,274,17,1,0,0,0,275,280,5,72,0,0,276,277,5,62,0,0,277,279,
        5,72,0,0,278,276,1,0,0,0,279,282,1,0,0,0,280,278,1,0,0,0,280,281,
        1,0,0,0,281,19,1,0,0,0,282,280,1,0,0,0,283,285,5,51,0,0,284,283,
        1,0,0,0,284,285,1,0,0,0,285,286,1,0,0,0,286,289,5,65,0,0,287,289,
        5,66,0,0,288,284,1,0,0,0,288,287,1,0,0,0,289,21,1,0,0,0,290,295,
        3,46,23,0,291,292,5,62,0,0,292,294,3,46,23,0,293,291,1,0,0,0,294,
        297,1,0,0,0,295,293,1,0,0,0,295,296,1,0,0,0,296,23,1,0,0,0,297,295,
        1,0,0,0,298,305,3,26,13,0,299,301,5,62,0,0,300,302,3,26,13,0,301,
        300,1,0,0,0,301,302,1,0,0,0,302,304,1,0,0,0,303,299,1,0,0,0,304,
        307,1,0,0,0,305,303,1,0,0,0,305,306,1,0,0,0,306,25,1,0,0,0,307,305,
        1,0,0,0,308,311,3,46,23,0,309,310,5,64,0,0,310,312,3,46,23,0,311,
        309,1,0,0,0,311,312,1,0,0,0,312,316,1,0,0,0,313,316,3,28,14,0,314,
        316,3,30,15,0,315,308,1,0,0,0,315,313,1,0,0,0,315,314,1,0,0,0,316,
        27,1,0,0,0,317,322,5,67,0,0,318,319,5,58,0,0,319,320,3,22,11,0,320,
        321,5,59,0,0,321,323,1,0,0,0,322,318,1,0,0,0,322,323,1,0,0,0,323,
        29,1,0,0,0,324,325,5,69,0,0,325,326,5,58,0,0,326,329,3,46,23,0,327,
        328,5,62,0,0,328,330,3,46,23,0,329,327,1,0,0,0,329,330,1,0,0,0,330,
        331,1,0,0,0,331,332,5,59,0,0,332,31,1,0,0,0,333,337,5,66,0,0,334,
        337,3,28,14,0,335,337,3,30,15,0,336,333,1,0,0,0,336,334,1,0,0,0,
        336,335,1,0,0,0,337,33,1,0,0,0,338,339,5,58,0,0,339,344,3,46,23,
        0,340,341,5,62,0,0,341,343,3,36,18,0,342,340,1,0,0,0,343,346,1,0,
        0,0,344,342,1,0,0,0,344,345,1,0,0,0,345,347,1,0,0,0,346,344,1,0,
        0,0,347,348,5,59,0,0,348,35,1,0,0,0,349,350,7,4,0,0,350,351,5,57,
        0,0,351,352,3,46,23,0,352,37,1,0,0,0,353,354,5,72,0,0,354,355,5,
        60,0,0,355,356,3,22,11,0,356,357,5,61,0,0,357,370,1,0,0,0,358,359,
        5,72,0,0,359,360,5,58,0,0,360,363,3,46,23,0,361,362,5,62,0,0,362,
        364,3,46,23,0,363,361,1,0,0,0,363,364,1,0,0,0,364,365,1,0,0,0,365,
        366,5,59,0,0,366,370,1,0,0,0,367,370,5,70,0,0,368,370,5,72,0,0,369,
        353,1,0,0,0,369,358,1,0,0,0,369,367,1,0,0,0,369,368,1,0,0,0,370,
        39,1,0,0,0,371,376,3,38,19,0,372,373,5,62,0,0,373,375,3,38,19,0,
        374,372,1,0,0,0,375,378,1,0,0,0,376,374,1,0,0,0,376,377,1,0,0,0,
        377,41,1,0,0,0,378,376,1,0,0,0,379,382,3,46,23,0,380,381,5,64,0,
        0,381,383,3,46,23,0,382,380,1,0,0,0,382,383,1,0,0,0,383,43,1,0,0,
        0,384,385,5,72,0,0,385,386,5,60,0,0,386,391,3,42,21,0,387,388,5,
        62,0,0,388,390,3,42,21,0,389,387,1,0,0,0,390,393,1,0,0,0,391,389,
        1,0,0,0,391,392,1,0,0,0,392,394,1,0,0,0,393,391,1,0,0,0,394,403,
        5,61,0,0,395,396,5,58,0,0,396,399,3,46,23,0,397,398,5,62,0,0,398,
        400,3,46,23,0,399,397,1,0,0,0,399,400,1,0,0,0,400,401,1,0,0,0,401,
        402,5,59,0,0,402,404,1,0,0,0,403,395,1,0,0,0,403,404,1,0,0,0,404,
        418,1,0,0,0,405,406,5,72,0,0,406,407,5,58,0,0,407,410,3,46,23,0,
        408,409,5,62,0,0,409,411,3,46,23,0,410,408,1,0,0,0,410,411,1,0,0,
        0,411,412,1,0,0,0,412,413,5,59,0,0,413,418,1,0,0,0,414,415,5,72,
        0,0,415,416,5,64,0,0,416,418,3,46,23,0,417,384,1,0,0,0,417,405,1,
        0,0,0,417,414,1,0,0,0,418,45,1,0,0,0,419,420,6,23,-1,0,420,421,7,
        5,0,0,421,424,3,46,23,7,422,424,3,48,24,0,423,419,1,0,0,0,423,422,
        1,0,0,0,424,442,1,0,0,0,425,426,10,6,0,0,426,427,5,46,0,0,427,441,
        3,46,23,7,428,429,10,5,0,0,429,430,7,6,0,0,430,441,3,46,23,6,431,
        432,10,4,0,0,432,433,7,7,0,0,433,441,3,46,23,5,434,435,10,3,0,0,
        435,436,7,8,0,0,436,441,3,46,23,4,437,438,10,2,0,0,438,439,7,9,0,
        0,439,441,3,46,23,3,440,425,1,0,0,0,440,428,1,0,0,0,440,431,1,0,
        0,0,440,434,1,0,0,0,440,437,1,0,0,0,441,444,1,0,0,0,442,440,1,0,
        0,0,442,443,1,0,0,0,443,47,1,0,0,0,444,442,1,0,0,0,445,481,5,65,
        0,0,446,481,5,66,0,0,447,481,5,68,0,0,448,449,5,72,0,0,449,450,5,
        58,0,0,450,451,3,46,23,0,451,452,5,64,0,0,452,453,3,46,23,0,453,
        454,5,59,0,0,454,481,1,0,0,0,455,461,5,71,0,0,456,458,5,58,0,0,457,
        459,3,22,11,0,458,457,1,0,0,0,458,459,1,0,0,0,459,460,1,0,0,0,460,
        462,5,59,0,0,461,456,1,0,0,0,461,462,1,0,0,0,462,481,1,0,0,0,463,
        464,5,72,0,0,464,466,5,58,0,0,465,467,3,22,11,0,466,465,1,0,0,0,
        466,467,1,0,0,0,467,468,1,0,0,0,468,481,5,59,0,0,469,470,5,72,0,
        0,470,471,5,60,0,0,471,472,3,22,11,0,472,473,5,61,0,0,473,481,1,
        0,0,0,474,481,5,70,0,0,475,481,5,72,0,0,476,477,5,58,0,0,477,478,
        3,46,23,0,478,479,5,59,0,0,479,481,1,0,0,0,480,445,1,0,0,0,480,446,
        1,0,0,0,480,447,1,0,0,0,480,448,1,0,0,0,480,455,1,0,0,0,480,463,
        1,0,0,0,480,469,1,0,0,0,480,474,1,0,0,0,480,475,1,0,0,0,480,476,
        1,0,0,0,481,49,1,0,0,0,55,53,59,62,65,79,83,86,94,99,112,126,129,
        145,149,172,182,191,199,212,217,240,243,251,254,259,266,271,280,
        284,288,295,301,305,311,315,322,329,336,344,363,369,376,382,391,
        399,403,410,417,423,440,442,458,461,466,480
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
                     "'DIM'", "'READ'", "'DATA'", "'RESTORE'", "'OPEN'", 
                     "'CLOSE'", "'WRITE'", "'REMOVE'", "'RECORD'", "'SETERR'", 
                     "'RETRY'", "'PRECISION'", "'DEF'", "'FNEND'", "'END'", 
                     "'STOP'", "'SERIAL'", "'MKEYED'", "'AND'", "'OR'", 
                     "'^'", "'!'", "'*'", "'/'", "'+'", "'-'", "'<='", "'>='", 
                     "'<>'", "'<'", "'>'", "'='", "'('", "')'", "'['", "']'", 
                     "','", "';'", "':'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "'@'" ]

    symbolicNames = [ "<INVALID>", "LET", "PRINT", "INPUT", "IF", "THEN", 
                      "ELSE", "ENDIF", "FI", "FOR", "TO", "STEP", "NEXT", 
                      "WHILE", "WEND", "REPEAT", "UNTIL", "SWITCH", "CASE", 
                      "DEFAULT", "BREAK", "SWEND", "GOTO", "GOSUB", "RETURN", 
                      "ON", "DIM", "READ", "DATA", "RESTORE", "OPEN", "CLOSE", 
                      "WRITE", "REMOVE", "RECORD", "SETERR", "RETRY", "PRECISION", 
                      "DEF", "FNEND", "END", "STOP", "SERIAL", "MKEYED", 
                      "AND", "OR", "POW", "BANG", "STAR", "SLASH", "PLUS", 
                      "MINUS", "LE", "GE", "NE", "LT", "GT", "EQ", "LPAREN", 
                      "RPAREN", "LBRACK", "RBRACK", "COMMA", "SEMI", "COLON", 
                      "NUMBER", "STRING", "MNEMONIC", "HEXSTRING", "AT", 
                      "FIELDREF", "FNNAME", "IDENT", "CONTINUATION", "REMARK", 
                      "NEWLINE", "WS" ]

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
    RULE_mnemonic = 14
    RULE_atPos = 15
    RULE_inputPrompt = 16
    RULE_ioOpts = 17
    RULE_ioOpt = 18
    RULE_lvalue = 19
    RULE_lvalueList = 20
    RULE_dimRange = 21
    RULE_dimItem = 22
    RULE_expr = 23
    RULE_primary = 24

    ruleNames =  [ "program", "line", "lineNumber", "label", "statementList", 
                   "statement", "createArgs", "createArg", "target", "paramList", 
                   "dataItem", "exprList", "printList", "printItem", "mnemonic", 
                   "atPos", "inputPrompt", "ioOpts", "ioOpt", "lvalue", 
                   "lvalueList", "dimRange", "dimItem", "expr", "primary" ]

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
    OPEN=30
    CLOSE=31
    WRITE=32
    REMOVE=33
    RECORD=34
    SETERR=35
    RETRY=36
    PRECISION=37
    DEF=38
    FNEND=39
    END=40
    STOP=41
    SERIAL=42
    MKEYED=43
    AND=44
    OR=45
    POW=46
    BANG=47
    STAR=48
    SLASH=49
    PLUS=50
    MINUS=51
    LE=52
    GE=53
    NE=54
    LT=55
    GT=56
    EQ=57
    LPAREN=58
    RPAREN=59
    LBRACK=60
    RBRACK=61
    COMMA=62
    SEMI=63
    COLON=64
    NUMBER=65
    STRING=66
    MNEMONIC=67
    HEXSTRING=68
    AT=69
    FIELDREF=70
    FNNAME=71
    IDENT=72
    CONTINUATION=73
    REMARK=74
    NEWLINE=75
    WS=76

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
            self.state = 53
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17575006172126) != 0) or ((((_la - 65)) & ~0x3f) == 0 and ((1 << (_la - 65)) & 1185) != 0):
                self.state = 50
                self.line()
                self.state = 55
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 56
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
            self.state = 59
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==65:
                self.state = 58
                self.lineNumber()


            self.state = 62
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 61
                self.label()


            self.state = 65
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 17575006172126) != 0) or _la==70 or _la==72:
                self.state = 64
                self.statementList()


            self.state = 67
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
            self.state = 69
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
            self.state = 71
            self.match(BBxParser.IDENT)
            self.state = 72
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
            self.state = 74
            self.statement()
            self.state = 79
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 75
                    self.match(BBxParser.SEMI)
                    self.state = 76
                    self.statement() 
                self.state = 81
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

            self.state = 83
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.state = 82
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
            self.state = 259
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                localctx = BBxParser.AssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==1:
                    self.state = 85
                    self.match(BBxParser.LET)


                self.state = 88
                self.lvalue()
                self.state = 89
                self.match(BBxParser.EQ)
                self.state = 90
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BBxParser.PrintStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 92
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==32):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 94
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 66848793) != 0):
                    self.state = 93
                    self.printList()


                pass

            elif la_ == 3:
                localctx = BBxParser.PrintFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 96
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==32):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 97
                self.ioOpts()
                self.state = 99
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 66848793) != 0):
                    self.state = 98
                    self.printList()


                pass

            elif la_ == 4:
                localctx = BBxParser.WriteRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 101
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==2 or _la==32):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 102
                self.match(BBxParser.RECORD)
                self.state = 103
                self.ioOpts()
                self.state = 104
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BBxParser.InputStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 106
                self.match(BBxParser.INPUT)
                self.state = 112
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while ((((_la - 66)) & ~0x3f) == 0 and ((1 << (_la - 66)) & 11) != 0):
                    self.state = 107
                    self.inputPrompt()
                    self.state = 108
                    self.match(BBxParser.COMMA)
                    self.state = 114
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 115
                self.lvalueList()
                pass

            elif la_ == 6:
                localctx = BBxParser.InputFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 116
                self.match(BBxParser.INPUT)
                self.state = 117
                self.ioOpts()
                self.state = 118
                self.lvalueList()
                pass

            elif la_ == 7:
                localctx = BBxParser.IfInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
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
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 124
                    self.match(BBxParser.ELSE)
                    self.state = 125
                    self.statementList()


                self.state = 129
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
                if la_ == 1:
                    self.state = 128
                    self.match(BBxParser.FI)


                pass

            elif la_ == 8:
                localctx = BBxParser.IfBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 131
                self.match(BBxParser.IF)
                self.state = 132
                self.expr(0)
                self.state = 133
                self.match(BBxParser.THEN)
                pass

            elif la_ == 9:
                localctx = BBxParser.ElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 135
                self.match(BBxParser.ELSE)
                pass

            elif la_ == 10:
                localctx = BBxParser.EndifStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 136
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

            elif la_ == 12:
                localctx = BBxParser.NextStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 147
                self.match(BBxParser.NEXT)
                self.state = 149
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==72:
                    self.state = 148
                    self.match(BBxParser.IDENT)


                pass

            elif la_ == 13:
                localctx = BBxParser.WhileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 151
                self.match(BBxParser.WHILE)
                self.state = 152
                self.expr(0)
                pass

            elif la_ == 14:
                localctx = BBxParser.WendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 153
                self.match(BBxParser.WEND)
                pass

            elif la_ == 15:
                localctx = BBxParser.RepeatStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 15)
                self.state = 154
                self.match(BBxParser.REPEAT)
                pass

            elif la_ == 16:
                localctx = BBxParser.UntilStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 16)
                self.state = 155
                self.match(BBxParser.UNTIL)
                self.state = 156
                self.expr(0)
                pass

            elif la_ == 17:
                localctx = BBxParser.SwitchStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 17)
                self.state = 157
                self.match(BBxParser.SWITCH)
                self.state = 158
                self.expr(0)
                pass

            elif la_ == 18:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 18)
                self.state = 159
                self.match(BBxParser.CASE)
                self.state = 160
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 19:
                localctx = BBxParser.CaseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 19)
                self.state = 161
                self.match(BBxParser.CASE)
                self.state = 162
                self.expr(0)
                pass

            elif la_ == 20:
                localctx = BBxParser.DefaultStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 20)
                self.state = 163
                self.match(BBxParser.DEFAULT)
                pass

            elif la_ == 21:
                localctx = BBxParser.BreakStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 21)
                self.state = 164
                self.match(BBxParser.BREAK)
                pass

            elif la_ == 22:
                localctx = BBxParser.SwendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 22)
                self.state = 165
                self.match(BBxParser.SWEND)
                pass

            elif la_ == 23:
                localctx = BBxParser.GotoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 23)
                self.state = 166
                self.match(BBxParser.GOTO)
                self.state = 167
                self.target()
                pass

            elif la_ == 24:
                localctx = BBxParser.GosubStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 24)
                self.state = 168
                self.match(BBxParser.GOSUB)
                self.state = 169
                self.target()
                pass

            elif la_ == 25:
                localctx = BBxParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 25)
                self.state = 170
                self.match(BBxParser.RETURN)
                self.state = 172
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 61605913) != 0):
                    self.state = 171
                    self.expr(0)


                pass

            elif la_ == 26:
                localctx = BBxParser.OnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 26)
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
                while _la==62:
                    self.state = 178
                    self.match(BBxParser.COMMA)
                    self.state = 179
                    self.target()
                    self.state = 184
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 27:
                localctx = BBxParser.DimStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 27)
                self.state = 185
                self.match(BBxParser.DIM)
                self.state = 186
                self.dimItem()
                self.state = 191
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==62:
                    self.state = 187
                    self.match(BBxParser.COMMA)
                    self.state = 188
                    self.dimItem()
                    self.state = 193
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 28:
                localctx = BBxParser.ReadDataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 28)
                self.state = 194
                self.match(BBxParser.READ)
                self.state = 195
                self.lvalueList()
                pass

            elif la_ == 29:
                localctx = BBxParser.ReadFileStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 29)
                self.state = 196
                self.match(BBxParser.READ)
                self.state = 197
                self.ioOpts()
                self.state = 199
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==70 or _la==72:
                    self.state = 198
                    self.lvalueList()


                pass

            elif la_ == 30:
                localctx = BBxParser.ReadRecordStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 30)
                self.state = 201
                self.match(BBxParser.READ)
                self.state = 202
                self.match(BBxParser.RECORD)
                self.state = 203
                self.ioOpts()
                self.state = 204
                self.lvalue()
                pass

            elif la_ == 31:
                localctx = BBxParser.DataStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 31)
                self.state = 206
                self.match(BBxParser.DATA)
                self.state = 207
                self.dataItem()
                self.state = 212
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==62:
                    self.state = 208
                    self.match(BBxParser.COMMA)
                    self.state = 209
                    self.dataItem()
                    self.state = 214
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 32:
                localctx = BBxParser.RestoreStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 32)
                self.state = 215
                self.match(BBxParser.RESTORE)
                self.state = 217
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65 or _la==72:
                    self.state = 216
                    self.target()


                pass

            elif la_ == 33:
                localctx = BBxParser.OpenStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 33)
                self.state = 219
                self.match(BBxParser.OPEN)
                self.state = 220
                self.ioOpts()
                self.state = 221
                self.expr(0)
                pass

            elif la_ == 34:
                localctx = BBxParser.SerialStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 34)
                self.state = 223
                self.match(BBxParser.SERIAL)
                self.state = 224
                self.createArgs()
                pass

            elif la_ == 35:
                localctx = BBxParser.MkeyedStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 35)
                self.state = 225
                self.match(BBxParser.MKEYED)
                self.state = 226
                self.createArgs()
                pass

            elif la_ == 36:
                localctx = BBxParser.CloseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 36)
                self.state = 227
                self.match(BBxParser.CLOSE)
                self.state = 228
                self.ioOpts()
                pass

            elif la_ == 37:
                localctx = BBxParser.RemoveStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 37)
                self.state = 229
                self.match(BBxParser.REMOVE)
                self.state = 230
                self.ioOpts()
                pass

            elif la_ == 38:
                localctx = BBxParser.SeterrStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 38)
                self.state = 231
                self.match(BBxParser.SETERR)
                self.state = 232
                self.target()
                pass

            elif la_ == 39:
                localctx = BBxParser.RetryStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 39)
                self.state = 233
                self.match(BBxParser.RETRY)
                pass

            elif la_ == 40:
                localctx = BBxParser.PrecisionStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 40)
                self.state = 234
                self.match(BBxParser.PRECISION)
                self.state = 235
                self.expr(0)
                pass

            elif la_ == 41:
                localctx = BBxParser.DefInlineStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 41)
                self.state = 236
                self.match(BBxParser.DEF)
                self.state = 237
                self.match(BBxParser.FNNAME)
                self.state = 243
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==58:
                    self.state = 238
                    self.match(BBxParser.LPAREN)
                    self.state = 240
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==72:
                        self.state = 239
                        self.paramList()


                    self.state = 242
                    self.match(BBxParser.RPAREN)


                self.state = 245
                self.match(BBxParser.EQ)
                self.state = 246
                self.expr(0)
                pass

            elif la_ == 42:
                localctx = BBxParser.DefBlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 42)
                self.state = 247
                self.match(BBxParser.DEF)
                self.state = 248
                self.match(BBxParser.FNNAME)
                self.state = 254
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==58:
                    self.state = 249
                    self.match(BBxParser.LPAREN)
                    self.state = 251
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==72:
                        self.state = 250
                        self.paramList()


                    self.state = 253
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 43:
                localctx = BBxParser.FnendStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 43)
                self.state = 256
                self.match(BBxParser.FNEND)
                pass

            elif la_ == 44:
                localctx = BBxParser.EndStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 44)
                self.state = 257
                self.match(BBxParser.END)
                pass

            elif la_ == 45:
                localctx = BBxParser.StopStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 45)
                self.state = 258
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
            self.state = 261
            self.expr(0)
            self.state = 266
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 262
                self.match(BBxParser.COMMA)
                self.state = 263
                self.createArg()
                self.state = 268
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
            self.state = 271
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,26,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 269
                self.ioOpt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 270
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
            self.state = 273
            _la = self._input.LA(1)
            if not(_la==65 or _la==72):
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
            self.state = 275
            self.match(BBxParser.IDENT)
            self.state = 280
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 276
                self.match(BBxParser.COMMA)
                self.state = 277
                self.match(BBxParser.IDENT)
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
            self.state = 288
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [51, 65]:
                self.enterOuterAlt(localctx, 1)
                self.state = 284
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==51:
                    self.state = 283
                    self.match(BBxParser.MINUS)


                self.state = 286
                self.match(BBxParser.NUMBER)
                pass
            elif token in [66]:
                self.enterOuterAlt(localctx, 2)
                self.state = 287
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
            self.state = 290
            self.expr(0)
            self.state = 295
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 291
                self.match(BBxParser.COMMA)
                self.state = 292
                self.expr(0)
                self.state = 297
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
            self.state = 298
            self.printItem()
            self.state = 305
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 299
                self.match(BBxParser.COMMA)
                self.state = 301
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 66848793) != 0):
                    self.state = 300
                    self.printItem()


                self.state = 307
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
        self.enterRule(localctx, 26, self.RULE_printItem)
        self._la = 0 # Token type
        try:
            self.state = 315
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [47, 50, 51, 58, 65, 66, 68, 70, 71, 72]:
                self.enterOuterAlt(localctx, 1)
                self.state = 308
                self.expr(0)
                self.state = 311
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==64:
                    self.state = 309
                    self.match(BBxParser.COLON)
                    self.state = 310
                    self.expr(0)


                pass
            elif token in [67]:
                self.enterOuterAlt(localctx, 2)
                self.state = 313
                self.mnemonic()
                pass
            elif token in [69]:
                self.enterOuterAlt(localctx, 3)
                self.state = 314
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
        self.enterRule(localctx, 28, self.RULE_mnemonic)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 317
            self.match(BBxParser.MNEMONIC)
            self.state = 322
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 318
                self.match(BBxParser.LPAREN)
                self.state = 319
                self.exprList()
                self.state = 320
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
        self.enterRule(localctx, 30, self.RULE_atPos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 324
            self.match(BBxParser.AT)
            self.state = 325
            self.match(BBxParser.LPAREN)
            self.state = 326
            self.expr(0)
            self.state = 329
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==62:
                self.state = 327
                self.match(BBxParser.COMMA)
                self.state = 328
                self.expr(0)


            self.state = 331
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
        self.enterRule(localctx, 32, self.RULE_inputPrompt)
        try:
            self.state = 336
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [66]:
                self.enterOuterAlt(localctx, 1)
                self.state = 333
                self.match(BBxParser.STRING)
                pass
            elif token in [67]:
                self.enterOuterAlt(localctx, 2)
                self.state = 334
                self.mnemonic()
                pass
            elif token in [69]:
                self.enterOuterAlt(localctx, 3)
                self.state = 335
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
        self.enterRule(localctx, 34, self.RULE_ioOpts)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 338
            self.match(BBxParser.LPAREN)
            self.state = 339
            self.expr(0)
            self.state = 344
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 340
                self.match(BBxParser.COMMA)
                self.state = 341
                self.ioOpt()
                self.state = 346
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 347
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
        self.enterRule(localctx, 36, self.RULE_ioOpt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 349
            _la = self._input.LA(1)
            if not(_la==40 or _la==72):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 350
            self.match(BBxParser.EQ)
            self.state = 351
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
        self.enterRule(localctx, 38, self.RULE_lvalue)
        self._la = 0 # Token type
        try:
            self.state = 369
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                localctx = BBxParser.ArrayLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 353
                self.match(BBxParser.IDENT)
                self.state = 354
                self.match(BBxParser.LBRACK)
                self.state = 355
                self.exprList()
                self.state = 356
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 2:
                localctx = BBxParser.SubstrLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 358
                self.match(BBxParser.IDENT)
                self.state = 359
                self.match(BBxParser.LPAREN)
                self.state = 360
                self.expr(0)
                self.state = 363
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62:
                    self.state = 361
                    self.match(BBxParser.COMMA)
                    self.state = 362
                    self.expr(0)


                self.state = 365
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.FieldLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 367
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 4:
                localctx = BBxParser.VarLvalueContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 368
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
        self.enterRule(localctx, 40, self.RULE_lvalueList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 371
            self.lvalue()
            self.state = 376
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62:
                self.state = 372
                self.match(BBxParser.COMMA)
                self.state = 373
                self.lvalue()
                self.state = 378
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
        self.enterRule(localctx, 42, self.RULE_dimRange)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 379
            self.expr(0)
            self.state = 382
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==64:
                self.state = 380
                self.match(BBxParser.COLON)
                self.state = 381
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
        self.enterRule(localctx, 44, self.RULE_dimItem)
        self._la = 0 # Token type
        try:
            self.state = 417
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,47,self._ctx)
            if la_ == 1:
                localctx = BBxParser.DimArrayContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 384
                self.match(BBxParser.IDENT)
                self.state = 385
                self.match(BBxParser.LBRACK)
                self.state = 386
                self.dimRange()
                self.state = 391
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==62:
                    self.state = 387
                    self.match(BBxParser.COMMA)
                    self.state = 388
                    self.dimRange()
                    self.state = 393
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 394
                self.match(BBxParser.RBRACK)
                self.state = 403
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==58:
                    self.state = 395
                    self.match(BBxParser.LPAREN)
                    self.state = 396
                    self.expr(0)
                    self.state = 399
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==62:
                        self.state = 397
                        self.match(BBxParser.COMMA)
                        self.state = 398
                        self.expr(0)


                    self.state = 401
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 2:
                localctx = BBxParser.DimStringContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 405
                self.match(BBxParser.IDENT)
                self.state = 406
                self.match(BBxParser.LPAREN)
                self.state = 407
                self.expr(0)
                self.state = 410
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62:
                    self.state = 408
                    self.match(BBxParser.COMMA)
                    self.state = 409
                    self.expr(0)


                self.state = 412
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = BBxParser.DimTemplateContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 414
                self.match(BBxParser.IDENT)
                self.state = 415
                self.match(BBxParser.COLON)
                self.state = 416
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
        _startState = 46
        self.enterRecursionRule(localctx, 46, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 423
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [47, 50, 51]:
                localctx = BBxParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 420
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3518437208883200) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 421
                self.expr(7)
                pass
            elif token in [58, 65, 66, 68, 70, 71, 72]:
                localctx = BBxParser.PrimaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 422
                self.primary()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 442
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,50,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 440
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,49,self._ctx)
                    if la_ == 1:
                        localctx = BBxParser.PowExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 425
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 426
                        self.match(BBxParser.POW)
                        self.state = 427
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = BBxParser.MulExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 428
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 429
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==48 or _la==49):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 430
                        self.expr(6)
                        pass

                    elif la_ == 3:
                        localctx = BBxParser.AddExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 431
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 432
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==50 or _la==51):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 433
                        self.expr(5)
                        pass

                    elif la_ == 4:
                        localctx = BBxParser.CmpExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 434
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 435
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 283726776524341248) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 436
                        self.expr(4)
                        pass

                    elif la_ == 5:
                        localctx = BBxParser.LogicExprContext(self, BBxParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 437
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 438
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==44 or _la==45):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 439
                        self.expr(3)
                        pass

             
                self.state = 444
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
        self.enterRule(localctx, 48, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 480
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,54,self._ctx)
            if la_ == 1:
                localctx = BBxParser.NumberLitContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 445
                self.match(BBxParser.NUMBER)
                pass

            elif la_ == 2:
                localctx = BBxParser.StringLitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 446
                self.match(BBxParser.STRING)
                pass

            elif la_ == 3:
                localctx = BBxParser.HexLitContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 447
                self.match(BBxParser.HEXSTRING)
                pass

            elif la_ == 4:
                localctx = BBxParser.MaskCallContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 448
                self.match(BBxParser.IDENT)
                self.state = 449
                self.match(BBxParser.LPAREN)
                self.state = 450
                self.expr(0)
                self.state = 451
                self.match(BBxParser.COLON)
                self.state = 452
                self.expr(0)
                self.state = 453
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 5:
                localctx = BBxParser.UserFnCallContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 455
                self.match(BBxParser.FNNAME)
                self.state = 461
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
                if la_ == 1:
                    self.state = 456
                    self.match(BBxParser.LPAREN)
                    self.state = 458
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 61605913) != 0):
                        self.state = 457
                        self.exprList()


                    self.state = 460
                    self.match(BBxParser.RPAREN)


                pass

            elif la_ == 6:
                localctx = BBxParser.CallOrSubstrContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 463
                self.match(BBxParser.IDENT)
                self.state = 464
                self.match(BBxParser.LPAREN)
                self.state = 466
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 47)) & ~0x3f) == 0 and ((1 << (_la - 47)) & 61605913) != 0):
                    self.state = 465
                    self.exprList()


                self.state = 468
                self.match(BBxParser.RPAREN)
                pass

            elif la_ == 7:
                localctx = BBxParser.ArrayElemContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 469
                self.match(BBxParser.IDENT)
                self.state = 470
                self.match(BBxParser.LBRACK)
                self.state = 471
                self.exprList()
                self.state = 472
                self.match(BBxParser.RBRACK)
                pass

            elif la_ == 8:
                localctx = BBxParser.FieldRefContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 474
                self.match(BBxParser.FIELDREF)
                pass

            elif la_ == 9:
                localctx = BBxParser.VariableContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 475
                self.match(BBxParser.IDENT)
                pass

            elif la_ == 10:
                localctx = BBxParser.ParensContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 476
                self.match(BBxParser.LPAREN)
                self.state = 477
                self.expr(0)
                self.state = 478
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
        self._predicates[23] = self.expr_sempred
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
         




