/**
 * script.js — Netflix Content Recommender
 * Memanggil Flask API (/titles, /recommend) dan menampilkan
 * hasil rekomendasi ke dalam grid card.
 */

const API_BASE_URL = "http://127.0.0.1:5000";

const titleInput = document.getElementById("titleInput");
const titleSuggestions = document.getElementById("titleSuggestions");
const searchBtn = document.getElementById("searchBtn");
const resultsGrid = document.getElementById("resultsGrid");
const statusMessage = document.getElementById("statusMessage");

// --- Load daftar judul untuk autocomplete saat halaman dibuka ---
window.addEventListener("DOMContentLoaded", loadTitleSuggestions);

searchBtn.addEventListener("click", handleSearch);
titleInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") handleSearch();
});

async function loadTitleSuggestions() {
  try {
    const response = await fetch(`${API_BASE_URL}/titles`);
    if (!response.ok) return; // gagal load suggestion bukan error fatal, diamkan saja

    const data = await response.json();
    // Batasi jumlah opsi datalist biar browser tidak berat (ambil 500 pertama)
    const limitedTitles = data.titles.slice(0, 500);

    titleSuggestions.innerHTML = limitedTitles
      .map((t) => `<option value="${escapeHtml(t)}"></option>`)
      .join("");
  } catch (error) {
    console.warn("Gagal memuat daftar judul untuk autocomplete:", error);
  }
}

async function handleSearch() {
  const title = titleInput.value.trim();

  if (!title) {
    showStatus("Masukkan judul film atau series terlebih dahulu.", "error");
    return;
  }

  setLoadingState(true);
  showStatus("Mencari rekomendasi...", "loading");
  resultsGrid.innerHTML = "";

  try {
    const recommendations = await fetchRecommendations(title);
    renderResults(recommendations, title);
  } catch (error) {
    showStatus(error.message, "error");
  } finally {
    setLoadingState(false);
  }
}

async function fetchRecommendations(title) {
  const response = await fetch(`${API_BASE_URL}/recommend`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, top_n: 10 }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.error || "Terjadi kesalahan saat mengambil rekomendasi.");
  }

  return data.recommendations;
}

function renderResults(recommendations, searchedTitle) {
  if (!recommendations || recommendations.length === 0) {
    showStatus(`Tidak ada rekomendasi ditemukan untuk "${searchedTitle}".`, "error");
    return;
  }

  showStatus(`Menampilkan ${recommendations.length} rekomendasi untuk "${searchedTitle}":`, "");

  resultsGrid.innerHTML = recommendations
    .map((item) => {
      const scorePercent = (item.similarity_score * 100).toFixed(1);
      return `
        <div class="recommendation-card">
          <span class="card-type">${escapeHtml(item.type)}</span>
          <h3>${escapeHtml(item.title)}</h3>
          <p class="card-genres">${escapeHtml(item.listed_in)}</p>
          <p class="card-score">Kemiripan: <strong>${scorePercent}%</strong></p>
        </div>
      `;
    })
    .join("");
}

function showStatus(message, type) {
  statusMessage.textContent = message;
  statusMessage.className = "status-message" + (type ? ` ${type}` : "");
}

function setLoadingState(isLoading) {
  searchBtn.disabled = isLoading;
  searchBtn.textContent = isLoading ? "Mencari..." : "Cari Rekomendasi";
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}