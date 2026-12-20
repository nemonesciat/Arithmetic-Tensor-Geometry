// PowerShell 7, from this directory:
// Add-Type -Path ./DirectProfiles.cs
// [DirectProfiles]::Count()
// Enumerate the nine monomial coefficients directly, without interpolation.
using System;
using System.Collections.Generic;

public static class DirectProfiles {
    static readonly int[][] points = {
        new[]{1,0}, new[]{1,1}, new[]{1,2}, new[]{1,3}, new[]{0,1}, new[]{2,1}
    };
    static int[] Basis(int[] p) => new[]{p[0]*p[0], p[0]*p[1], p[1]*p[1]};

    // Each row tabulates one partial polynomial on the 36 points.
    static byte[][] Table(int first, int length) {
        var table = new byte[1 << (3*length)][];
        for (int i=0; i<table.Length; ++i) table[i]=new byte[36];
        int j=0;
        foreach (var x in points) foreach (var y in points) {
            var a=Basis(x);
            var b=Basis(y);
            for (int i=0; i<table.Length; ++i) {
                int sum=0;
                for (int k=0; k<length; ++k) {
                    int m=first+k;
                    sum+=((i>>(3*k))&7)*a[m/3]*b[m%3];
                }
                table[i][j]=(byte)(sum&7);
            }
            ++j;
        }
        return table;
    }
    public static int Count() {
        var left=Table(0,4);
        var right=Table(4,5);
        var codes=new HashSet<(ulong,ulong)>();
        ulong[] cost={3,0,1,0,2,0,1,0};
        foreach (var a in left) foreach (var b in right) {
            ulong lo=0, hi=0;
            for (int j=0; j<18; ++j) {
                lo=(lo<<2)|cost[(a[j]+b[j])&7];
                hi=(hi<<2)|cost[(a[j+18]+b[j+18])&7];
            }
            codes.Add((lo,hi));
        }
        return codes.Count;
    }
}
