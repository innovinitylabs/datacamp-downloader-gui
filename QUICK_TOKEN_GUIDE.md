# 🚨 QUICK TOKEN GUIDE

## You're Using the Wrong Token!

You're pasting a **JWT token** (long token with dots), but you need the **`_dct` cookie value** (short token).

## 🔍 How to Get the Correct Token:

### Step 1: Go to DataCamp
- Visit [datacamp.com](https://datacamp.com)
- **Make sure you're logged in** (with Google)

### Step 2: Open Developer Tools
- Press `F12` or `Cmd + Opt + I` (Mac)
- Click **"Application"** tab (Chrome) or **"Storage"** tab (Firefox)

### Step 3: Find the Cookie
- In the left sidebar, expand **"Cookies"**
- Click on **`https://www.datacamp.com`**
- Look for the cookie named **`_dct`** (NOT `_dcj` or others)

### Step 4: Copy the Value
- Copy the **Value** field of the `_dct` cookie
- It should be **20-50 characters** long (much shorter than JWT)

## ❌ What You're Using (Wrong):
```
eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJneUZvOVJGU21lTUIzcGZRNk1oMkhFa182dksySDYxR05tbF9aSENZZzdnIn0.eyJleHAiOjE3NjQxMDYwMDEsImlhdCI6MTc1NjMzMDAwMSwiYXV0aF90aW1lIjoxNzU2MzMwMDAxLCJqdGkiOiIyMzRjZDRlYi01ODFlLTRhYTEtYTc0Yy1lMGQ5MDJkYWVkNTkiLCJpc3MiOiJodHRwczovL2F1dGguZGF0YWNhbXAuY29tL3JlYWxtcy9kYXRhY2FtcC11c2VycyIsImF1ZCI6ImFjY291bnQiLCJzdWIiOiI4MmNhODNlMi1lYWVlLTRlNjYtOTVlOC01MDg3NDEzZWM1MGYiLCJ0eXAiOiJCZWFyZXIiLCJhenAiOiJEQjJEMkI1Ri1ERUM4LTQyMjUtQkNBQS0xRDM0NTA0RDg2OTYiLCJzaWQiOiI1YWJmMjJmMy0xNmI2LTQxYTYtOWI0Yi1lYzFiZTE1NTU5YmQiLCJhY3IiOiIxIiwicmVhbG1fYWNjZXNzIjp7InJvbGVzIjpbIm9mZmxpbmVfYWNjZXNzIiwidW1hX2F1dGhvcml6YXRpb24iLCJkZWZhdWx0LXJvbGVzLWRhdGFjYW1wLXVzZXJzIl19LCJyZXNvdXJjZV9hY2Nlc3MiOnsiYWNjb3VudCI6eyJyb2xlcyI6WyJtYW5hZ2UtYWNjb3VudCIsIm1hbmFnZS1hY2NvdW50LWxpbmtzIiwidmlldy1wcm9maWxlIl19fSwic2NvcGUiOiJvcGVuaWQgZW1haWwgZGMtdXNlci1pZCBwcm9maWxlIiwiZW1haWxfdmVyaWZpZWQiOnRydWUsInVzZXJfaWQiOjEzNjY0NzMxLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJyYWphc2VrYXJjMTE0MkBnbWFpbC5jb20iLCJpZGVudGl0eV9wcm92aWRlcl9hbGlhcyI6Imdvb2dsZSIsImVtYWlsIjoicmFqYXNla2FyYzExNDJAZ21haWwuY29tIn0.dyGj1ncXEu1EUzkDgGvDgZnj5TLRDblGkNxbFc8naDAk2jV47r3w9Qivpt-uVKG_TjYN1J3nBQJ7VADpqlwvDxXvWj7FQ8etFni4_kwO8f7Nbrl_-oHy5U9r2me7jjGLwQaCwwaUUdb0Wl5IhXC2xepHHdrTFflK20c3zW4hSTkqfGKwD6u8EGzGLIJz_SZqfwc2gDno1c4UTEkw1mBU1v4mx_mNsLQPvr6Lpajrt2KZrVS5McCMXGnfwtR6VmNTZVWa3BeLgxc485s_csrxgiUQNrTOeqnEPhYRUyFSRjfCHi4ehDJvQMQteGpuHK_DjYbPIJP1jz8Jn86RONKOdw
```

## ✅ What You Need (Correct):
```
abc123def456ghi789jkl
```

## 🎯 Next Steps:
1. **Get the `_dct` cookie value** from your browser
2. **Go to** `http://localhost:4200`
3. **Paste the short `_dct` value** (not the JWT)
4. **Click "Login"**
5. **Start downloading!**

The web GUI is now running with the correct virtual environment! 🎉
