/* ===================================================================
   Student Assignment Tracker — main.js
   Lightweight vanilla JS for client-side enhancements
   =================================================================== */

"use strict";

// ── Delete confirmation ──────────────────────────────────────────
function confirmDelete() {
  return window.confirm("🗑️  Delete this assignment? This cannot be undone.");
}

// ── Toast notification helper ────────────────────────────────────
function showToast(message, duration = 2800) {
  // Remove any existing toast first
  const existing = document.querySelector(".toast");
  if (existing) existing.remove();

  const toast = document.createElement("div");
  toast.className = "toast";
  toast.textContent = message;
  document.body.appendChild(toast);

  // Trigger animation on next frame
  requestAnimationFrame(() => {
    requestAnimationFrame(() => toast.classList.add("show"));
  });

  setTimeout(() => {
    toast.classList.remove("show");
    setTimeout(() => toast.remove(), 400);
  }, duration);
}

// ── Highlight today's due assignments ───────────────────────────
function highlightDueToday() {
  const todayISO = new Date().toISOString().slice(0, 10);
  document.querySelectorAll(".due-date").forEach(el => {
    // The text is "📅 Due: YYYY-MM-DD"
    if (el.textContent.includes(todayISO)) {
      el.style.color = "#e67e22";
      el.style.fontWeight = "700";
      el.title = "Due today!";
    }
  });
}

// ── Character counter for description textarea ───────────────────
function initCharCounter() {
  const textarea  = document.getElementById("description");
  const counter   = document.getElementById("charCount");
  if (!textarea || !counter) return;

  function update() {
    const len = textarea.value.length;
    counter.textContent = `${len} / 500`;
    counter.style.color = len > 450 ? "#e74c3c" : "";
  }
  textarea.addEventListener("input", update);
  update(); // init on page load (for edit form pre-fill)
}

// ── Form validation ──────────────────────────────────────────────
function initFormValidation() {
  const form = document.getElementById("assignForm");
  if (!form) return;

  form.addEventListener("submit", function (e) {
    const title   = document.getElementById("title");
    const subject = document.getElementById("subject");
    const dueDate = document.getElementById("due_date");

    let valid = true;

    [title, subject, dueDate].forEach(field => {
      if (!field) return;
      if (!field.value.trim()) {
        field.classList.add("field-error");
        valid = false;
      } else {
        field.classList.remove("field-error");
      }
    });

    if (!valid) {
      e.preventDefault();
      showToast("⚠️  Please fill in all required fields.");
    }
  });

  // Remove error highlight on input
  document.querySelectorAll(".form-control").forEach(field => {
    field.addEventListener("input", () => field.classList.remove("field-error"));
  });
}

// ── Set min date for due_date to today ───────────────────────────
function initDateMin() {
  const dateField = document.getElementById("due_date");
  if (dateField && !dateField.value) {
    // Only set min on Add form (no existing value)
    dateField.min = new Date().toISOString().slice(0, 10);
  }
}

// ── Keyboard shortcut: Ctrl/Cmd + Enter submits form ────────────
function initKeyboardShortcuts() {
  const form = document.getElementById("assignForm");
  if (!form) return;

  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      form.requestSubmit();
    }
  });
}

// ── Show toast on page load based on URL param ───────────────────
function checkActionParam() {
  const params = new URLSearchParams(window.location.search);
  if (params.get("saved") === "1") {
    showToast("✅  Assignment saved successfully!");
    // Clean the URL without reload
    history.replaceState(null, "", window.location.pathname);
  }
}

// ── Animate assignment cards on load ────────────────────────────
function animateCards() {
  const cards = document.querySelectorAll(".assignment-card");
  cards.forEach((card, i) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(14px)";
    card.style.transition = `opacity 0.3s ease ${i * 40}ms, transform 0.3s ease ${i * 40}ms`;
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        card.style.opacity = "";
        card.style.transform = "";
      });
    });
  });
}

// ── Add field-error style dynamically ───────────────────────────
(function injectErrorStyle() {
  const style = document.createElement("style");
  style.textContent = `
    .form-control.field-error {
      border-color: #e74c3c !important;
      background: #fff5f5 !important;
      box-shadow: 0 0 0 3px rgba(231,76,60,.15) !important;
      animation: shake 0.3s ease;
    }
    @keyframes shake {
      0%,100% { transform: translateX(0); }
      25%      { transform: translateX(-5px); }
      75%      { transform: translateX(5px); }
    }
  `;
  document.head.appendChild(style);
})();

// ── Init on DOM ready ────────────────────────────────────────────
document.addEventListener("DOMContentLoaded", function () {
  highlightDueToday();
  initCharCounter();
  initFormValidation();
  initDateMin();
  initKeyboardShortcuts();
  checkActionParam();
  animateCards();
});
