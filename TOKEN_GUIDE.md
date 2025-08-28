# DataCamp Token Guide

## 🚨 Important: You Need the `_dct` Cookie, Not a JWT Token!

The DataCamp Downloader requires the `_dct` cookie value from your browser, not a JWT token.

## How to Get Your `_dct` Token

### Chrome/Edge Browser:
1. **Go to DataCamp**: Visit [datacamp.com](https://datacamp.com) and log in
2. **Open Developer Tools**: Press `F12` or `Cmd + Opt + I` (Mac)
3. **Go to Application Tab**: Click "Application" in the developer tools
4. **Find Cookies**: In the left sidebar, expand "Cookies" → click `https://www.datacamp.com`
5. **Look for `_dct`**: Find the cookie named `_dct` (not `_dcj` or others)
6. **Copy the Value**: Copy the **Value** field (it will be much shorter than a JWT)

### Firefox Browser:
1. **Go to DataCamp**: Visit [datacamp.com](https://datacamp.com) and log in
2. **Open Developer Tools**: Press `F12` or `Cmd + Opt + I` (Mac)
3. **Go to Storage Tab**: Click "Storage" in the developer tools
4. **Find Cookies**: In the left sidebar, expand "Cookies" → click `https://www.datacamp.com`
5. **Look for `_dct`**: Find the cookie named `_dct`
6. **Copy the Value**: Copy the **Value** field

### Safari Browser:
1. **Enable Developer Menu**: Safari → Preferences → Advanced → "Show Develop menu in menu bar"
2. **Go to DataCamp**: Visit [datacamp.com](https://datacamp.com) and log in
3. **Open Developer Tools**: Develop → Show Web Inspector
4. **Go to Storage Tab**: Click "Storage" in the developer tools
5. **Find Cookies**: In the left sidebar, expand "Cookies" → click `https://www.datacamp.com`
6. **Look for `_dct`**: Find the cookie named `_dct`
7. **Copy the Value**: Copy the **Value** field

## What the Token Looks Like

The `_dct` token is typically:
- **Much shorter** than a JWT token
- **Usually 20-50 characters** long
- **Contains letters and numbers**
- **No dots or special formatting**

Example: `abc123def456ghi789jkl`

## Common Mistakes

❌ **Don't use**: JWT tokens (long tokens with dots, like `eyJhbGciOiJSUzI1NiIsInR5cCI...`)
❌ **Don't use**: `_dcj` cookie value
❌ **Don't use**: Authorization headers
❌ **Don't use**: Bearer tokens

✅ **Do use**: The `_dct` cookie value from your browser

## Using the Token

1. **Copy the `_dct` value** from your browser
2. **Go to the web GUI**: `http://localhost:4200`
3. **Paste the token** in the "DataCamp Token" field
4. **Click "Login"**
5. **Start downloading** your courses!

## Troubleshooting

- **"Login failed"**: Make sure you're using the `_dct` cookie value, not a JWT
- **"Token not found"**: Make sure you're logged into DataCamp in your browser
- **"Invalid token"**: Try refreshing the DataCamp page and getting a fresh `_dct` value
