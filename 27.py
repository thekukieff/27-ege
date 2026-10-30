"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA 27 ЗАДАНИЕ"

def L(x1,y1,x2,y2):
    return ((x1-x2)**2+(y1-y2)**2)**0.5

namespace assignment;

/// <summary>Проверьте ход фигуры на пустой шахматной доске.</summary>
     public static class Cond1ChessValidator
    {
        public static bool IsValidMove(string piece, string from, string to)
        {


            if (piece == "слон")
            {
                return IsValidMoveToDiagonal(from, to);
            }

            if (piece == "ферзь")
            {
                return IsValidMoveToHeightOrWidth(from, to) || IsValidMoveToDiagonal(from, to);
            }

            if (piece == "ладья")
            {
                return IsValidMoveToHeightOrWidth(from, to);
            }

            if (piece == "конь")
            {
                return IsValidMoveFromKnight(from, to);
            }

            else
            {
                return IsValidMoveFromKing(from, to);
            }
        }


        public static bool IsValidMoveToDiagonal(string from, string to)
        {
            string lettersInChessBoard = "abcdefgh";

            if (Math.Abs(int.Parse(from[1].ToString()) - int.Parse(to[1].ToString())) == Math.Abs(lettersInChessBoard.IndexOf(to[0]) - lettersInChessBoard.IndexOf(from[0])))
            {
                return true;
            }
            return false;

        }

        public static bool IsValidMoveToHeightOrWidth(string from, string to)
        {
            if ((to[1] == from[1] || from[0] == to[0]))
            {
                return true;
            }
            return false;
        }

        public static bool IsValidMoveFromKing(string from, string to)
        {
            if ((IsValidMoveToDiagonal(from, to) || IsValidMoveToHeightOrWidth(from, to)) && Math.Abs(int.Parse(to[1].ToString()) - int.Parse(from[1].ToString())) == 1)
            {
                return true;
            }

            return false;
        }

        public static bool IsValidMoveFromKnight(string from, string to)
        {
            string lettersInChessBoard = "abcdefgh";
            int countSquareForMoveKnight = 3;
            if ((Math.Abs(lettersInChessBoard.IndexOf(to[0]) - lettersInChessBoard.IndexOf(from[0])) + int.Parse(from[1].ToString()) - int.Parse(to[1].ToString()) == countSquareForMoveKnight) && !IsValidMoveFromKing(from, to))
            {
                return true;
            }
            return false;
        }
    }
 

    
#
# # f = open("27_A_29357.txt")
# # arr1 = []
# # arr2 = []
# # for i in f.readlines():
# #     x,y,h = i.replace(",",".").split()
# #     if float(y)>15:arr1.append([float(x),float(y),h])
# #     else:
# #         arr2.append([float(x), float(y), h])
# #
# # if len(arr1)<len(arr2): arr = arr1
# # else: arr = arr2
# #
# # minl = 81845646546546
# #
# # for c in arr:
# #     l = 0
# #     for t in arr:
# #         l+=L(c[0],c[1],t[0],t[1])
# #     if l<minl: minl = l; xc = c[0]; yc = c[1]
# # print(xc,yc)
# #
# # minl = 81845646546546
# #
# #
# # for c in arr:
# #     x,y,h = c
# #     if h[0] == "M" and h[-3:] == "III":
# #         if L(xc,yc,x,y)< minl: minl = L(xc,yc,x,y); xg = x; yg = y
# #
# # print(xg*10000, yg*10000)
# # g = []
# #
# #
# # f = open("27-9033b.txt")
# # arr1 = []
# # arr2 = []
# # arr3 = []
# # for a in f.readlines():
# #     x,y,h = a.replace(",",".").split()
# #     g.append(h[1])
# #     if float(y)>24: arr1.append([float(x),float(y),h])
# #     elif float(y) > 15: arr2.append([float(x),float(y),h])
# #     elif float(y) > 10: arr3.append([float(x),float(y),h])
# #     else: print("ERrror")
# # # print(*arr2)
# # print(set(g))
# #
# #
# # for c in arr1:
# #     minl = 7864598375983
# #
# #     for c in arr1:
# #         l = 0
# #         for t in arr1:
# #             l+=L(c[0],c[1],t[0],t[1])
# #         if l < minl: minl = l; xc1 = c[0]; yc1 = c[1]
# #     # print(minl)
# # print(xc1,yc1)
# #
# #
# # #
# # minl = 3754359373
# #
# # for c in arr2:
# #     l = 0
# #     for t in arr2:
# #         l+=L(c[0],c[1],t[0],t[1])
# #     if l < minl: minl = l; xc2 = c[0]; yc2 = c[1]
# # print(xc2,yc2)
# # #
# # minl = 294242344455
# #
# #
# # for c in arr3:
# #     l = 0
# #     for t in arr3:
# #         l+=L(c[0],c[1],t[0],t[1])
# #     if l < minl: minl = l; xc3 = c[0]; yc3 = c[1]
# # print(xc3,yc3)
# #
# #
# #
# #
# #
# #
# #
# # temp1 = []
# #
# # for c in arr1:
# #     x,y,h = c
# #     if int(h[1]) >= 8 :
# #         temp1.append(c)
# #
# #
# # temp2 = []
# # for c in arr2:
# #     x,y,h = c
# #     if int(h[1]) >= 8 :
# #         temp2.append(c)
# #
# # temp3 = []
# # for c in arr3:
# #     x,y,h = c
# #
# #     if int(h[1]) >= 8 :
# #         temp3.append(c)
# #
# # t = []
# #
# # for x in range(len(temp1)-1):
# #     for c in range(x+1, len(temp2)):
# #          t.append(L(temp1[x][0], temp1[x][1], temp2[c][0], temp2[c][1]))
# #
# # for x in range(len(temp1)-1):
# #     for c in range(x+1, len(temp3)):
# #          t.append(L(temp1[x][0], temp1[x][1], temp3[c][0], temp3[c][1]))
# #
# # for x in range(len(temp2)-1):
# #     for c in range(x+1, len(temp3)):
# #          t.append(L(temp2[x][0], temp2[x][1], temp3[c][0], temp3[c][1]))
# #
# # print(min(t)*10000)
# # print(set(g))
# # minl = 2987342784982
# #
# # t = []
# # g = 0
# # for x in range(len(temp1)-1):
# #     for y in range(x+1,len(temp1)):
# #             t.append((L(temp1[x][0], temp1[x][1], temp1[y][0], temp1[y][1])))
# # g+=sum(t)
# # print(t)
# # for x in range(len(temp3)-1):
# #     for y in range(x+1,len(temp3)):
# #             t.append((L(temp3[x][0], temp3[x][1], temp3[y][0], temp3[y][1])))
# #
# # g+=sum(t)
# # for x in range(len(temp2)-1):
# #     for y in range(x+1,len(temp2)):
# #         t.append((L(temp2[x][0], temp2[x][1], temp2[y][0], temp2[y][1])))
# # g+=sum(t)
# #
# # print(sum(t)/len(t)*10000)
# # #
# # print(*t)
# # print(sum(t)/len(t)*10000)
# # maxl1 = 0
# #
# # for c in arr1:
# #     x,y,h = c
# #     if h[-3:] == "VII":
# #         minl1 = min(minl1, L(x,y,xc1,yc1))
# #         maxl1 = max(maxl1,L(x,y,xc1,yc1))
# #
# # minl2 = 29424234455
# # maxl2 = 0
# # for c in arr2:
# #     x,y,h = c
# #     if h[-3:] == "VII":
# #         minl2 = min(minl2, L(x,y,xc2,yc2))
# #         maxl2 = max(maxl2,L(x,y,xc2,yc2))
# # print(int(min(minl1,minl2)*10000), int(max(maxl1,maxl2)*10000) )
#
# # for c in arr:
# #     x,y,h = c
# #     if h[0] == "M" and h[-3:] == "III":
# #         if L(xc,yc,x,y)< minl: minl = L(xc,yc,x,y); xg = x; yg = y
#
#
# # f = open("27_A_29080.txt")
# # arr1 = []
# # arr2 = []
# # for c in f.readlines():
# #     x,y,h = c.replace(",",".").split()
# #     if float(y) > 10: arr1. append([float(x),float(y),h])
# #     elif float(y) < 8: arr2.append([float(x),float(y),h])
# #
# # minl = 289424324
# # arr = []
# # if len(arr1)>len(arr2):
# #     arr = arr1[:]
# # else:
# #     arr = arr2[:]
# #
# # for t in arr:
# #     l = 0
# #     for t2 in arr:
# #         l += min(L(t[0],t[1],t2[0],t2[1]), minl)
# #
# #     if l < minl:
# #         minl = l
# #         xc,yc = t[0],t[1]
# # print(xc, yc)
# #
# # temp = []
# # for x in arr1+arr2:
# #     h = x[2]
# #     if h != "VII" and h[1] == "3" and h[0] == "L":
# #         temp.append(L(xc,yc,x[0],x[1]))
# # print(max(temp)*10000)
# #A1 = 73624 A2 =70820
# #B1 = 189261 B2 = 225666
# f = open("27_B_29080.txt")
# arr1 = []
# arr2 = []
# arr3 = []
# for c in f.readlines():
#     x,y,h = c.replace(",",".").split()
#     if float(y)>24: arr1.append([float(x),float(y),h])
#     elif float(y) > 15: arr2.append([float(x),float(y),h])
#     elif float(y) > 10: arr3.append([float(x),float(y),h])
#
# t1 = []
# for c in arr1:
#     x,y,h = c
#     if h[0] == "L":
#         t1.append(c)
#
# t2 = []
# for c in arr2:
#     x,y,h = c
#     if h[0] == "L":
#         t2.append(c)
# t3 = []
# for c in arr3:
#     x,y,h = c
#     if h[0] == "L":
#         t3.append(c)
# #
#
#
# # maxarr = max(len(t1),len(t2),len(t3)
# # minarr = min(len(t1),len(t2),len(t3)
#
#
# minl = 234243234
# for c in arr1:
#     l = 0
#     for t in arr1:
#         l+=L(c[0],c[1],t[0],t[1])
#     if l < minl: minl = l; xc1 = c[0]; yc1 = c[1]
#
# minl = 273842834
# for c in arr3:
#     l = 0
#     for t in arr3:
#         l+=L(c[0],c[1],t[0],t[1])
#     if l < minl: minl = l; xc2 = c[0]; yc2 = c[1]
# # print(L(xc1,yc1,xc2,yc2)*10000)
#
# t = []
# i = 0
#
# # test = [int(i) for i in range(1,100)]
# # test1 = [int(i) for i in range(1,1000)]
# #
# # tee = []
# #
# #
# # for x in range(len(test)-1):
# #     for y in range(x+1,len(test1)):
# #         tee.append(x+y)
#
# # for x in range(len(arr1)-1):
# #     for y in range(x+1,len(arr2)):
# #         t.append(L(arr1[x][0],arr1[x][1],arr2[y][0], arr2[y][1]))
# #
# # for x in range(len(arr1) - 1):
# #     for y in range(x + 1, len(arr3)):
# #         t.append(L(arr1[x][0], arr1[x][1], arr3[y][0], arr3[y][1]))
# #
# # for x in range(len(arr2) - 1):
# #     for y in range(x + 1, len(arr3)):
# #         t.append(L(arr2[x][0], arr2[x][1], arr3[y][0], arr3[y][1]))
# #
# # print(max(t)*10000)
#
# # r = t1+t2+arr3
# #
# # for i in t1+t2+t3:
# #     for c in t1+t2+t3:
# #         t.append(L(i[0],i[1],c[0],c[1]))
# # print(max(t)*10000)
# #
# # # for c in t1+t2+t3:
# # #     for t in t1+t2+t3:
# # #
#
# print()


#A1 = 69511 A2 = 75573
#B1 = 283355; B2 = 271055
# f = open("27_A_29079.txt")
# arr1 = []
# arr2 = []
# for c in f.readlines():
#     x,y,h = c.replace(",",'.').split()
#     if float(y) > 10: arr1.append([float(x),float(y),h])
#     elif float(y) < 8: arr2.append([float(x),float(y),h])
#
# minl = 23424324
# for c in arr1:
#     l = 0
#     for t in arr1:
#         l+=L(t[0],t[1],c[0],c[1])
#     if l<minl: minl = l; xc1 = c[0]; yc1 = c[1]
#
# minl = 23424324
# for c in arr2:
#     l = 0
#     for t in arr2:
#         l += L(t[0], t[1], c[0], c[1])
#     if l < minl: minl = l; xc2 = c[0]; yc2 = c[1]
#
# t1 = []
# t2 = []
# for x in arr1:
#     h = x[2]
#     if h[0] == "N" and "IV" in h:
#         t1.append(x)
# for x in arr2:
#     h = x[2]
#     if h[0] == "N" and "IV" in h:
#         t2.append(x)
# minl = 0
# for x in t2:
#     minl = max(L(x[0],x[1],xc1,yc1),minl)
# for x in t1:
#     minl = max(L(x[0], x[1], xc2, yc2),minl)
# print(minl*10000)
#
#

# f = open("27_B_29079.txt")
# arr1 = []
# arr2 = []
# arr3 = []
# for c in f.readlines():
#     x,y,h = c.replace(",",".").split()
#     if float(y)>24: arr1.append([float(x),float(y),h])
#     elif float(y) > 15: arr2.append([float(x),float(y),h])
#     elif float(y) > 10: arr3.append([float(x),float(y),h])
#
# print(len(arr1),len(arr2),len(arr3))
#
# minl = 2847284792
#
# arr = arr1[:]
# t = []
#
# for x in arr:
#     h = x[2]
#     if h[0] == "J" and h[-1] == "V" and not("I" in h):t.append(x[1]);
# print(max(t)*10000)


# for x in arr:
#     l = 0
#     for t in arr:
#         l+=L(x[0],x[1],t[0],t[1])
#     if minl > l: minl = l; xc = x[0]; yc = x[1]
# t = []
#
# for c in arr1+arr2+arr3:
#     h = c[2]
#     if h[0] == "L" and h[1] == "3":
#         print(h)
#         t.append(L(xc,yc,c[0],c[1]))
# print(max(t)*10000)
