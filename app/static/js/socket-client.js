// Socket.io real-time client
const socket = io();

// Connection management
socket.on('connect', function() {
    console.log('Connected to server');
    updateConnectionStatus('connected');
    socket.emit('subscribe_events');
    socket.emit('subscribe_metrics');
    loadDashboard();
});

socket.on('disconnect', function() {
    console.log('Disconnected from server');
    updateConnectionStatus('disconnected');
});

socket.on('connection_response', function(data) {
    console.log('Server response:', data);
});

// Real-time event updates
socket.on('new_event', function(event) {
    console.log('New event:', event);
    addEventToList(event);
    loadDashboard();
});

socket.on('subscribed', function(data) {
    console.log('Subscribed to:', data.room);
});

socket.on('user_count', function(data) {
    document.getElementById('user-count').textContent = data.count;
});

socket.on('error', function(data) {
    console.error('Socket error:', data);
});

// Load initial dashboard data
function loadDashboard() {
    fetch('/api/dashboard/summary')
        .then(res => res.json())
        .then(data => {
            document.getElementById('user-total').textContent = data.user_count;
            document.getElementById('event-total').textContent = data.event_count;
            document.getElementById('metric-total').textContent = data.metric_count;
        })
        .catch(err => console.error('Error loading dashboard:', err));
}

// Add event to list
function addEventToList(event) {
    const container = document.getElementById('events-container');

    if (container.innerHTML.includes('Waiting for events')) {
        container.innerHTML = '';
    }

    const eventElement = document.createElement('div');
    eventElement.className = `event-item ${event.severity}`;
    eventElement.innerHTML = `
        <div class="event-title">${event.title}</div>
        <div class="event-meta">
            <span><span class="event-badge">${event.event_type}</span><span class="event-badge">${event.severity}</span></span>
            <span>${new Date(event.created_at).toLocaleTimeString()}</span>
        </div>
    `;

    container.insertBefore(eventElement, container.firstChild);

    // Keep only last 20 events
    while (container.children.length > 20) {
        container.removeChild(container.lastChild);
    }
}

// Form submission
document.getElementById('event-form').addEventListener('submit', function(e) {
    e.preventDefault();

    const eventData = {
        title: document.getElementById('event-title').value,
        description: document.getElementById('event-description').value,
        event_type: document.getElementById('event-type').value,
        severity: document.getElementById('event-severity').value
    };

    socket.emit('broadcast_event', eventData);

    // Reset form
    this.reset();

    // Show confirmation
    alert('Event created and broadcasted!');
});

// Connection status
function updateConnectionStatus(status) {
    const statusEl = document.getElementById('connection-status');
    if (status === 'connected') {
        statusEl.classList.remove('disconnected');
        statusEl.classList.add('connected');
        statusEl.textContent = '🟢 Connected';
    } else {
        statusEl.classList.remove('connected');
        statusEl.classList.add('disconnected');
        statusEl.textContent = '🔴 Disconnected';
    }
}

// Periodic updates
setInterval(function() {
    socket.emit('get_connected_users');
    loadDashboard();
}, 5000);
