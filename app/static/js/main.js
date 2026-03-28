document.getElementById("tripForm").addEventListener("submit", function(e) {
    e.preventDefault();

    const formData = new FormData(this);

    const location = formData.get("location");
    const days = formData.get("days");
    const type = formData.get("type");

    // 🔥 Redirect to results page
    window.location.href = `/results?location=${location}&days=${days}&type=${type}`;
});