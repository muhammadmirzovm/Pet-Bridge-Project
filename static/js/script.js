//activeness in activeness of pets start

document.addEventListener("DOMContentLoaded", function () {
    const purposeSelect = document.querySelector("#id_purpose");
    const priceInput = document.querySelector("#id_price").closest("p");
  
    function togglePriceInput() {
      if (purposeSelect.value === "selling") {
        priceInput.style.display = "block";
      } else {
        priceInput.style.display = "none";
      }
    }
  
    togglePriceInput(); // Run on page load
    purposeSelect.addEventListener("change", togglePriceInput); // Run on change
  });
  
//activeness in activeness of pets end

//staying in place after filtering start
window.onload = function () {
  if (window.location.search.length > 0) {
    const form = document.querySelector("form");
    if (form) {
      form.scrollIntoView({ behavior: "smooth" });
    }
  }
};
//endblock 

//slides autoplay start
$(document).ready(function() {
  // Initialize carousel with autoplay
  var carousel = new bootstrap.Carousel(document.getElementById('mainCarousel'), {
    interval: 3000, // Auto-slide every 3s
    wrap: true,     // Loop infinitely (optional)
    pause: "hover"  // Pause on hover
  });

  // Function to stop autoplay
  function stopAutoplay() {
    carousel.pause(); // Stop auto-sliding
    $("#mainCarousel").carousel('dispose'); // Remove auto-cycle (Bootstrap 5)
    $("#mainCarousel").removeAttr('data-bs-ride'); // Prevent re-initialization
  }

  // Detect manual slide changes (arrows/dots)
  $("#mainCarousel").on('slide.bs.carousel', function() {
    stopAutoplay();
  });

  // Enable touch/swipe for carousel (mobile)
  $("#mainCarousel").swipe({
    swipe: function(event, direction) {
      if (direction === 'left') {
        $(this).carousel('next');
      } else if (direction === 'right') {
        $(this).carousel('prev');
      }
      stopAutoplay(); // Stop autoplay after swipe
    },
    allowPageScroll: "vertical"
  });

  // Mouse drag support (desktop)
  let isDragging = false;
  let startX = 0;

  $("#mainCarousel").on({
    'mousedown': function(e) {
      isDragging = true;
      startX = e.pageX;
    },
    'mousemove': function(e) {
      if (!isDragging) return;
      const moveX = e.pageX - startX;
      if (Math.abs(moveX) > 50) {
        if (moveX > 0) {
          carousel.prev();
        } else {
          carousel.next();
        }
        stopAutoplay(); // Stop autoplay after drag
        isDragging = false;
      }
    },
    'mouseup': function() {
      isDragging = false;
    },
    'mouseleave': function() {
      isDragging = false;
    }
  });
});
//slides autoplay end

//django messages start
setTimeout(function() {
  const alerts = document.querySelectorAll('#message-container .alert');
  alerts.forEach(alert => {
    const bsAlert = new bootstrap.Alert(alert);
    bsAlert.close();
  });
}, 3000);
// django messages end 