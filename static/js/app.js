async function updateCartCount() {
    try {
        const res = await apiFetch('/api/cart/', 'GET');
        if (res.ok) {
            const data = await res.json();
            // Count total quantity
            let count = 0;
            data.forEach(item => { count += item.quantity });
            document.getElementById('cart-count').innerText = count;
        }
    } catch(e) {
        console.error("Cart update failed", e);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    updateCartCount();
});
