// Global variables
let currentSection = 'dashboard';
let orderItems = [];
let products = [];
let categories = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadDashboard();
    loadCategories();
    loadProducts();
    loadInventory();
    loadOrders();
});

// Navigation functions
function showSection(section, evt) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(s => s.style.display = 'none');
    
    // Show selected section
    document.getElementById(section + '-section').style.display = 'block';
    
    // Update navigation
    document.querySelectorAll('.nav-link').forEach(link => link.classList.remove('active'));
    if (evt && evt.target) {
        evt.target.classList.add('active');
    } else {
        // Fallback: activate by section id
        const link = Array.from(document.querySelectorAll('.nav-link'))
            .find(a => a.getAttribute('onclick') && a.getAttribute('onclick').includes(`'${section}'`));
        if (link) link.classList.add('active');
    }
    
    currentSection = section;
    
    // Load section-specific data
    switch(section) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'products':
            loadProducts();
            break;
        case 'categories':
            loadCategories();
            break;
        case 'inventory':
            loadInventory();
            break;
        case 'orders':
            loadOrders();
            break;
    }
}

// Dashboard functions
async function loadDashboard() {
    try {
        const response = await fetch('/api/dashboard/stats');
        const stats = await response.json();
        
        const statsCards = document.getElementById('stats-cards');
        statsCards.innerHTML = `
            <div class="col-md-3">
                <div class="stats-card">
                    <h3>${stats.total_products}</h3>
                    <p>Total Products</p>
                </div>
            </div>
            <div class="col-md-3">
                <div class="stats-card success">
                    <h3>${stats.total_categories}</h3>
                    <p>Categories</p>
                </div>
            </div>
            <div class="col-md-3">
                <div class="stats-card info">
                    <h3>${stats.total_orders}</h3>
                    <p>Total Orders</p>
                </div>
            </div>
            <div class="col-md-3">
                <div class="stats-card warning">
                    <h3>${stats.low_stock_items}</h3>
                    <p>Low Stock Items</p>
                </div>
            </div>
        `;
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

// Category functions
async function loadCategories() {
    try {
        const response = await fetch('/api/categories');
        categories = await response.json();
        
        const tableBody = document.getElementById('categories-table');
        tableBody.innerHTML = categories.map(cat => `
            <tr>
                <td>${cat.id}</td>
                <td>${cat.name}</td>
                <td>${cat.description || 'N/A'}</td>
                <td>
                    <button class="btn btn-sm btn-primary" onclick="editCategory(${cat.id})">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-sm btn-danger" onclick="deleteCategory(${cat.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            </tr>
        `).join('');
        
        // Update category select in product modal
        updateCategorySelect();
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

function showCategoryModal(categoryId = null) {
    const modal = new bootstrap.Modal(document.getElementById('categoryModal'));
    document.getElementById('categoryForm').reset();
    document.getElementById('categoryId').value = categoryId || '';
    
    if (categoryId) {
        const category = categories.find(cat => cat.id === categoryId);
        if (category) {
            document.getElementById('categoryName').value = category.name;
            document.getElementById('categoryDescription').value = category.description || '';
        }
    }
    
    modal.show();
}

async function saveCategory() {
    const categoryId = document.getElementById('categoryId').value;
    const name = document.getElementById('categoryName').value;
    const description = document.getElementById('categoryDescription').value;
    
    const data = { name, description };
    
    try {
        const url = categoryId ? `/api/categories/${categoryId}` : '/api/categories';
        const method = categoryId ? 'PUT' : 'POST';
        
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            bootstrap.Modal.getInstance(document.getElementById('categoryModal')).hide();
            loadCategories();
            showAlert('Category saved successfully!', 'success');
        } else {
            showAlert('Error saving category', 'danger');
        }
    } catch (error) {
        console.error('Error saving category:', error);
        showAlert('Error saving category', 'danger');
    }
}

async function deleteCategory(categoryId) {
    if (confirm('Are you sure you want to delete this category?')) {
        try {
            const response = await fetch(`/api/categories/${categoryId}`, {
                method: 'DELETE'
            });
            
            if (response.ok) {
                loadCategories();
                showAlert('Category deleted successfully!', 'success');
            } else {
                showAlert('Error deleting category', 'danger');
            }
        } catch (error) {
            console.error('Error deleting category:', error);
            showAlert('Error deleting category', 'danger');
        }
    }
}

function editCategory(categoryId) {
    showCategoryModal(categoryId);
}

// Product functions
async function loadProducts() {
    try {
        const response = await fetch('/api/products');
        products = await response.json();
        
        const tableBody = document.getElementById('products-table');
        tableBody.innerHTML = products.map(prod => `
            <tr>
                <td>${prod.id}</td>
                <td>${prod.name}</td>
                <td>${prod.category_name || 'N/A'}</td>
                <td>$${prod.price.toFixed(2)}</td>
                <td>${prod.sku}</td>
                <td class="${prod.inventory.quantity <= prod.inventory.min_stock_level ? 'low-stock' : 'in-stock'}">
                    ${prod.inventory.quantity}
                </td>
                <td>
                    <button class="btn btn-sm btn-primary" onclick="editProduct(${prod.id})">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-sm btn-danger" onclick="deleteProduct(${prod.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            </tr>
        `).join('');
        
        // Update product select in order modal
        updateProductSelect();
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

function showProductModal(productId = null) {
    const modal = new bootstrap.Modal(document.getElementById('productModal'));
    document.getElementById('productForm').reset();
    document.getElementById('productId').value = productId || '';
    
    if (productId) {
        const product = products.find(prod => prod.id === productId);
        if (product) {
            document.getElementById('productName').value = product.name;
            document.getElementById('productDescription').value = product.description || '';
            document.getElementById('productPrice').value = product.price;
            document.getElementById('productCategory').value = product.category_id;
            document.getElementById('productSku').value = product.sku;
            document.getElementById('productQuantity').value = product.inventory.quantity;
        }
    }
    
    modal.show();
}

async function saveProduct() {
    const productId = document.getElementById('productId').value;
    const name = document.getElementById('productName').value;
    const description = document.getElementById('productDescription').value;
    const price = parseFloat(document.getElementById('productPrice').value);
    const categoryId = parseInt(document.getElementById('productCategory').value);
    const sku = document.getElementById('productSku').value;
    const quantity = parseInt(document.getElementById('productQuantity').value);
    
    const data = { name, description, price, category_id: categoryId, sku, quantity };
    
    try {
        const url = productId ? `/api/products/${productId}` : '/api/products';
        const method = productId ? 'PUT' : 'POST';
        
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            bootstrap.Modal.getInstance(document.getElementById('productModal')).hide();
            loadProducts();
            loadInventory();
            showAlert('Product saved successfully!', 'success');
        } else {
            const errorData = await response.json();
            const errorMessage = errorData.error || 'Error saving product';
            showAlert(errorMessage, 'danger');
        }
    } catch (error) {
        console.error('Error saving product:', error);
        showAlert('Error saving product', 'danger');
    }
}

async function deleteProduct(productId) {
    if (confirm('Are you sure you want to delete this product?')) {
        try {
            const response = await fetch(`/api/products/${productId}`, {
                method: 'DELETE'
            });
            
            if (response.ok) {
                loadProducts();
                loadInventory();
                showAlert('Product deleted successfully!', 'success');
            } else {
                showAlert('Error deleting product', 'danger');
            }
        } catch (error) {
            console.error('Error deleting product:', error);
            showAlert('Error deleting product', 'danger');
        }
    }
}

function editProduct(productId) {
    showProductModal(productId);
}

// Inventory functions
async function loadInventory() {
    try {
        const response = await fetch('/api/inventory');
        const inventory = await response.json();
        
        const tableBody = document.getElementById('inventory-table');
        tableBody.innerHTML = inventory.map(item => `
            <tr>
                <td>${item.product_name}</td>
                <td>${item.sku}</td>
                <td>${item.quantity}</td>
                <td>${item.min_stock_level}</td>
                <td>
                    <span class="badge ${item.low_stock ? 'bg-warning' : 'bg-success'}">
                        ${item.low_stock ? 'Low Stock' : 'In Stock'}
                    </span>
                </td>
                <td>
                    <button class="btn btn-sm btn-primary" onclick="updateInventory(${item.product_id})">
                        <i class="fas fa-edit"></i> Update
                    </button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading inventory:', error);
    }
}

function updateInventory(productId) {
    const newQuantity = prompt('Enter new quantity:');
    if (newQuantity !== null && !isNaN(newQuantity)) {
        fetch(`/api/inventory/${productId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ quantity: parseInt(newQuantity) })
        })
        .then(response => response.json())
        .then(data => {
            loadInventory();
            loadProducts();
            showAlert('Inventory updated successfully!', 'success');
        })
        .catch(error => {
            console.error('Error updating inventory:', error);
            showAlert('Error updating inventory', 'danger');
        });
    }
}

// Order functions
async function loadOrders() {
    try {
        const response = await fetch('/api/orders');
        const orders = await response.json();
        
        const tableBody = document.getElementById('orders-table');
        tableBody.innerHTML = orders.map(order => `
            <tr>
                <td>${order.id}</td>
                <td>${order.customer_name}</td>
                <td>$${order.total_amount.toFixed(2)}</td>
                <td>
                    <span class="badge status-${order.status}">${order.status}</span>
                </td>
                <td>${new Date(order.created_at).toLocaleDateString()}</td>
                <td>
                    <button class="btn btn-sm btn-primary" onclick="viewOrder(${order.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                    <button class="btn btn-sm btn-success" onclick="updateOrderStatus(${order.id})">
                        <i class="fas fa-check"></i>
                    </button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading orders:', error);
    }
}

function showOrderModal() {
    const modal = new bootstrap.Modal(document.getElementById('orderModal'));
    document.getElementById('orderForm').reset();
    orderItems = [];
    updateOrderItems();
    modal.show();
}

function addOrderItem() {
    const productSelect = document.getElementById('productSelect');
    const quantityInput = document.getElementById('productQuantity');
    
    const productId = parseInt(productSelect.value);
    const quantity = parseInt(quantityInput.value);
    
    if (productId && quantity > 0) {
        const product = products.find(p => p.id === productId);
        if (product) {
            const existingItem = orderItems.find(item => item.product_id === productId);
            if (existingItem) {
                existingItem.quantity += quantity;
            } else {
                orderItems.push({
                    product_id: productId,
                    quantity: quantity,
                    price: product.price
                });
            }
            
            productSelect.value = '';
            quantityInput.value = '';
            updateOrderItems();
        }
    }
}

function updateOrderItems() {
    const container = document.getElementById('orderItems');
    container.innerHTML = orderItems.map((item, index) => {
        const product = products.find(p => p.id === item.product_id);
        return `
            <div class="order-item">
                <span>${product.name} x${item.quantity} - $${(item.price * item.quantity).toFixed(2)}</span>
                <button onclick="removeOrderItem(${index})">
                    <i class="fas fa-times"></i>
                </button>
            </div>
        `;
    }).join('');
    
    updateOrderTotal();
}

function removeOrderItem(index) {
    orderItems.splice(index, 1);
    updateOrderItems();
}

function updateOrderTotal() {
    const total = orderItems.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    document.getElementById('orderTotal').textContent = total.toFixed(2);
}

async function saveOrder() {
    const customerName = document.getElementById('customerName').value;
    const customerEmail = document.getElementById('customerEmail').value;
    
    if (!customerName || orderItems.length === 0) {
        showAlert('Please fill in customer name and add at least one item', 'warning');
        return;
    }
    
    const totalAmount = orderItems.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    
    const data = {
        customer_name: customerName,
        customer_email: customerEmail,
        total_amount: totalAmount,
        items: orderItems
    };
    
    try {
        const response = await fetch('/api/orders', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            bootstrap.Modal.getInstance(document.getElementById('orderModal')).hide();
            loadOrders();
            loadInventory();
            showAlert('Order created successfully!', 'success');
        } else {
            showAlert('Error creating order', 'danger');
        }
    } catch (error) {
        console.error('Error creating order:', error);
        showAlert('Error creating order', 'danger');
    }
}

function updateOrderStatus(orderId) {
    const newStatus = prompt('Enter new status (pending/completed/cancelled):');
    if (newStatus && ['pending', 'completed', 'cancelled'].includes(newStatus)) {
        fetch(`/api/orders/${orderId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: newStatus })
        })
        .then(response => response.json())
        .then(data => {
            loadOrders();
            showAlert('Order status updated successfully!', 'success');
        })
        .catch(error => {
            console.error('Error updating order status:', error);
            showAlert('Error updating order status', 'danger');
        });
    }
}

// Helper functions
function updateCategorySelect() {
    const select = document.getElementById('productCategory');
    select.innerHTML = categories.map(cat => 
        `<option value="${cat.id}">${cat.name}</option>`
    ).join('');
}

function updateProductSelect() {
    const select = document.getElementById('productSelect');
    select.innerHTML = '<option value="">Select Product</option>' + 
        products.map(prod => 
            `<option value="${prod.id}">${prod.name} - $${prod.price.toFixed(2)}</option>`
        ).join('');
}

function showAlert(message, type) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    alertDiv.style.top = '20px';
    alertDiv.style.right = '20px';
    alertDiv.style.zIndex = '9999';
    alertDiv.style.minWidth = '300px';
    alertDiv.style.boxShadow = '0 10px 30px rgba(0,0,0,0.2)';
    alertDiv.innerHTML = `
        <div class="d-flex align-items-center">
            <i class="fas ${type === 'success' ? 'fa-check-circle' : type === 'danger' ? 'fa-exclamation-circle' : 'fa-info-circle'} me-2"></i>
            <span>${message}</span>
            <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Add entrance animation
    setTimeout(() => {
        alertDiv.style.transform = 'translateX(0)';
        alertDiv.style.opacity = '1';
    }, 100);
    
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.style.transform = 'translateX(100%)';
            alertDiv.style.opacity = '0';
            setTimeout(() => {
                if (alertDiv.parentNode) {
                    alertDiv.parentNode.removeChild(alertDiv);
                }
            }, 300);
        }
    }, 4000);
}

// Add loading states to buttons
function setButtonLoading(button, loading = true) {
    if (loading) {
        button.disabled = true;
        button.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Loading...';
        button.classList.add('loading');
    } else {
        button.disabled = false;
        button.classList.remove('loading');
    }
}

// Enhanced form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// Add smooth scrolling to sections
function smoothScrollToSection(sectionId) {
    const section = document.getElementById(sectionId + '-section');
    if (section) {
        section.scrollIntoView({ 
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Add ripple effect to buttons
function addRippleEffect(button) {
    button.addEventListener('click', function(e) {
        const ripple = document.createElement('span');
        const rect = this.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;
        
        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = x + 'px';
        ripple.style.top = y + 'px';
        ripple.classList.add('ripple');
        
        this.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 600);
    });
}

// Initialize ripple effects on all buttons
document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.btn').forEach(button => {
        addRippleEffect(button);
    });
});
