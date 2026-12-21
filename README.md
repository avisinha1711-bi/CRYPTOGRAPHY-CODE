# A basic test encryption code with the public key of 19 and 99
For finding private key 
---

1. Let x be the private key;
2. x*19 ≡ 1 (mod (φ99))

3. φ(p) = p-1 (if p is coprime)
4. φ(p) = (a-1)(b-1) (whereas a and b are factors and p was not coprime)
---
In the given case 
---
5. φ(99) = (11-1)(9-1) = 80
6. so;
x*19 ≡ 1 (mod 80)
7. so private key is 59
---

so now;
any alphabet power 59 modulo 99 gives the encrypted code
