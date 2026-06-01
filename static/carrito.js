// Carrito de compras con localStorage
const CarritoApp = {
  items: [],
  
  init() {
    this.loadCart();
    this.attachEventListeners();
    this.updateCartUI();
  },
  
  loadCart() {
    const saved = localStorage.getItem('ecomarket-carrito');
    this.items = saved ? JSON.parse(saved) : [];
  },
  
  saveCart() {
    localStorage.setItem('ecomarket-carrito', JSON.stringify(this.items));
  },
  
  addItem(id, name, price, icon) {
    const existing = this.items.find(item => item.id === id);
    if (existing) {
      existing.qty += 1;
    } else {
      this.items.push({ id, name, price, icon, qty: 1 });
    }
    this.saveCart();
    this.updateCartUI();
    this.showNotification(`${name} agregado al carrito`);
  },
  
  removeItem(id) {
    this.items = this.items.filter(item => item.id !== id);
    this.saveCart();
    this.updateCartUI();
  },
  
  updateQty(id, qty) {
    const item = this.items.find(item => item.id === id);
    if (item) {
      item.qty = Math.max(1, qty);
      this.saveCart();
      this.updateCartUI();
    }
  },
  
  getTotal() {
    return this.items.reduce((sum, item) => sum + (item.price * item.qty), 0).toFixed(2);
  },
  
  attachEventListeners() {
    document.querySelectorAll('.add-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const card = btn.closest('.product-card');
        if (!card) return;
        const icon = card.querySelector('.product-img').textContent;
        const name = card.querySelector('.product-info h3').textContent;
        const priceText = card.querySelector('.price').textContent.replace('$', '');
        const price = parseFloat(priceText);
        const id = `prod-${name.replace(/\s+/g, '-')}`;
        CarritoApp.addItem(id, name, price, icon);
      });
    });
  },
  
  updateCartUI() {
    const btn = document.querySelector('.carrito-btn');
    if (btn) {
      const count = this.items.length > 0 ? this.items.reduce((sum, item) => sum + item.qty, 0) : 0;
      btn.textContent = `🛒 Carrito (${count})`;
    }
  },
  
  showNotification(msg) {
    const notif = document.createElement('div');
    notif.textContent = msg;
    notif.style.cssText = 'position:fixed;top:80px;right:20px;background:#4caf50;color:white;padding:12px 20px;border-radius:8px;z-index:9999;box-shadow:0 4px 12px rgba(0,0,0,0.15);animation:slideIn 0.4s ease-out;font-weight:600;';
    document.body.appendChild(notif);
    setTimeout(() => notif.remove(), 2000);
  }
};

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', () => {
  CarritoApp.init();
});
