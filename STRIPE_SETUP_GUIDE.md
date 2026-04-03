# Stripe Payment Setup Guide

## Step 1: Get Stripe Test Keys

1. Go to https://stripe.com and create a free account
2. After logging in, go to **Developers** → **API keys**
3. Make sure you're in **Test mode** (toggle in the top right)
4. Copy your keys:
   - **Publishable key** (starts with `pk_test_`)
   - **Secret key** (starts with `sk_test_`)

## Step 2: Configure Backend

Edit `Q-Learning-Backend/.env` and replace with your keys:

```
STRIPE_PUBLIC_KEY=pk_test_YOUR_KEY_HERE
STRIPE_SECRET_KEY=sk_test_YOUR_KEY_HERE
STRIPE_ENDPOINT_SECRET=whsec_YOUR_WEBHOOK_SECRET_HERE
EMAIL_USER=test@example.com
EMAIL_PASS=dummypassword
```

## Step 3: Configure Frontend

Edit `Q-Learning-Frontend-main/.env.local` and add:

```
NEXT_PUBLIC_BACKEND_URL=http://127.0.0.1:8000
NEXT_PUBLIC_STRIPE_PUBLIC_KEY=pk_test_YOUR_KEY_HERE
```

## Step 4: Restart Both Servers

After updating the .env files:
1. Stop both backend and frontend servers
2. Start them again

## Step 5: Test with Dummy Card

Use these Stripe test card numbers:

**Successful Payment:**
- Card Number: `4242 4242 4242 4242`
- Expiry: Any future date (e.g., 12/34)
- CVC: Any 3 digits (e.g., 123)
- ZIP: Any 5 digits (e.g., 12345)

**Other Test Cards:**
- Declined: `4000 0000 0000 0002`
- Requires Authentication: `4000 0025 0000 3155`

## Step 6: Test the Flow

1. Login with: devkrushndomadiya06@gmail.com / Dev@123#
2. Add courses to cart (courses 4-8 are not purchased yet)
3. Go to cart and click "Pay"
4. Enter the test card details
5. Complete payment
6. You should be redirected to success page
7. Check if you can now watch the course videos

## Troubleshooting

If payment doesn't work:
- Check browser console for errors
- Check backend terminal for errors
- Verify Stripe keys are correct
- Make sure you're using TEST mode keys (not live keys)
