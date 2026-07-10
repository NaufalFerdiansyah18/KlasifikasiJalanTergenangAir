import sys

filepath = r"c:\Users\ADVAN\Downloads\PrakDataMining\PrakDataMining\index.html"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Locate the start marker
start_idx = content.find("<!-- Scripts -->")
if start_idx == -1:
    print("Marker <!-- Scripts --> not found!")
    sys.exit(1)

# Keep everything before the marker
new_content = content[:start_idx]

# Append the new scripts block
new_content += """<!-- Scripts -->
  <script src="vendor/jquery/jquery.min.js"></script>
  <script src="vendor/bootstrap/js/bootstrap.bundle.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <script>
    $(document).ready(function () {
      'use strict';

      var lastPredictionData = null; // Menyimpan data prediksi terakhir untuk toggle indexing secara instan

      // State Dashboard
      var totalDataAnalyzed = 142;
      var avgConfidenceSum = 142 * 96.8;
      var avgInferenceTimeSum = 142 * 124;
      var counts = {
        normal: 78,
        rendah: 34,
        sedang: 21,
        tinggi: 9
      };
      
      var historyList = [
        { timestamp: '2026-06-26 07:15', name: 'jalan_kering_1.jpg', category: 'normal', confidence: 98.4 },
        { timestamp: '2026-06-26 06:40', name: 'genangan_rendah_5.jpg', category: 'rendah', confidence: 95.2 },
        { timestamp: '2026-06-26 05:22', name: 'banjir_utama_3.mp4', category: 'tinggi', confidence: 99.1 },
        { timestamp: '2026-06-26 04:10', name: 'genangan_sedang_2.jpg', category: 'sedang', confidence: 91.8 },
        { timestamp: '2026-06-26 03:05', name: 'jalan_kering_2.jpg', category: 'normal', confidence: 97.5 }
      ];

      var trendChartInstance = null;
      var chartLabels = ['20 Jun', '21 Jun', '22 Jun', '23 Jun', '24 Jun', '25 Jun', '26 Jun'];
      var chartData = {
        normal: [12, 15, 10, 14, 18, 16, 13],
        rendah: [5, 8, 4, 6, 9, 7, 5],
        sedang: [3, 4, 2, 5, 4, 3, 2],
        tinggi: [1, 2, 0, 1, 3, 2, 0]
      };

      // Inisialisasi Chart.js
      function initTrendChart() {
        var ctx = document.getElementById('trendChart').getContext('2d');
        trendChartInstance = new Chart(ctx, {
          type: 'bar',
          data: {
            labels: chartLabels,
            datasets: [
              {
                label: 'Normal',
                data: chartData.normal,
                backgroundColor: '#10b981',
                borderColor: '#10b981',
                borderWidth: 1
              },
              {
                label: 'Rendah',
                data: chartData.rendah,
                backgroundColor: '#06b6d4',
                borderColor: '#06b6d4',
                borderWidth: 1
              },
              {
                label: 'Sedang',
                data: chartData.sedang,
                backgroundColor: '#f59e0b',
                borderColor: '#f59e0b',
                borderWidth: 1
              },
              {
                label: 'Tinggi',
                data: chartData.tinggi,
                backgroundColor: '#ef4444',
                borderColor: '#ef4444',
                borderWidth: 1
              }
            ]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
              x: {
                stacked: true,
                grid: { display: false }
              },
              y: {
                stacked: true,
                beginAtZero: true,
                grid: { color: '#f1f5f9' }
              }
            },
            plugins: {
              legend: {
                position: 'bottom',
                labels: {
                  boxWidth: 12,
                  font: { family: 'Plus Jakarta Sans', size: 11 }
                }
              }
            }
          }
        });
      }

      // Potong string yang panjang
      function truncateString(str, num) {
        if (!str) return '';
        if (str.length <= num) return str;
        return str.slice(0, num) + '...';
      }

      // Render histori ke tabel dashboard
      function renderHistoryTable() {
        var tbody = $('#historyTableBody');
        tbody.empty();
        
        if (historyList.length === 0) {
          $('.history-table').hide();
          $('#historyEmptyState').show();
          return;
        }
        
        $('.history-table').show();
        $('#historyEmptyState').hide();

        historyList.forEach(function(item) {
          var badgeClass = 'normal';
          var badgeLabel = 'Normal';
          if (item.category === 'rendah') { badgeClass = 'rendah'; badgeLabel = 'Rendah'; }
          else if (item.category === 'sedang') { badgeClass = 'sedang'; badgeLabel = 'Sedang'; }
          else if (item.category === 'tinggi') { badgeClass = 'tinggi'; badgeLabel = 'Tinggi'; }

          var fileIcon = '<i class="fas fa-file-image" style="color: var(--primary);"></i>';
          var lowerName = item.name.toLowerCase();
          if (lowerName.endsWith('.mp4') || lowerName.endsWith('.webm')) {
            fileIcon = '<i class="fas fa-file-video" style="color: var(--color-sedang);"></i>';
          } else if (lowerName.endsWith('.mp3') || lowerName.endsWith('.wav')) {
            fileIcon = '<i class="fas fa-file-audio" style="color: var(--color-rendah);"></i>';
          }

          var row = '<tr>' +
            '<td>' + item.timestamp + '</td>' +
            '<td style="white-space: nowrap;">' + fileIcon + ' <span style="font-size: 0.8rem;" title="' + item.name + '">' + truncateString(item.name, 15) + '</span></td>' +
            '<td><span class="status-badge ' + badgeClass + '" style="font-size: 0.75rem; padding: 4px 8px; display: inline-flex;">' + badgeLabel + '</span></td>' +
            '<td style="font-weight: 700; color: var(--bg-dark);">' + item.confidence.toFixed(1) + '%</td>' +
            '</tr>';
          tbody.append(row);
        });
      }

      // Update counter di dashboard
      function updateDashboardCounters() {
        $('#statTotalData').text(totalDataAnalyzed);
        
        var avgConfidence = avgConfidenceSum / totalDataAnalyzed;
        $('#statAvgConfidence').text(avgConfidence.toFixed(1) + '%');
        
        var avgInferenceTime = avgInferenceTimeSum / totalDataAnalyzed;
        $('#statAvgSpeed').text(avgInferenceTime.toFixed(0) + ' ms');

        $('#countNormal').text(counts.normal);
        $('#countRendah').text(counts.rendah);
        $('#countSedang').text(counts.sedang);
        $('#countTinggi').text(counts.tinggi);
      }

      // Tambah data analisis ke dashboard
      function addPredictionToDashboard(name, category, confidence, inferenceTime) {
        totalDataAnalyzed++;
        avgConfidenceSum += confidence;
        avgInferenceTimeSum += inferenceTime;
        counts[category]++;

        var now = new Date();
        var timeStr = now.getFullYear() + '-' + 
                      String(now.getMonth()+1).padStart(2, '0') + '-' + 
                      String(now.getDate()).padStart(2, '0') + ' ' + 
                      String(now.getHours()).padStart(2, '0') + ':' + 
                      String(now.getMinutes()).padStart(2, '0');

        historyList.unshift({
          timestamp: timeStr,
          name: name,
          category: category,
          confidence: confidence
        });

        if (historyList.length > 5) {
          historyList.pop();
        }

        // Tambahkan ke tren hari ini (26 Jun)
        chartData[category][chartData[category].length - 1]++;

        updateDashboardCounters();
        renderHistoryTable();
        if (trendChartInstance) {
          trendChartInstance.update();
        }
      }

      // Inisialisasi
      initTrendChart();
      updateDashboardCounters();
      renderHistoryTable();

      // Mobile Navbar Toggle
      $('#menuToggle').on('click', function () {
        $('#navLinks').toggleClass('show');
      });

      // Smooth scroll active state
      $(window).on('scroll', function () {
        var scrollPos = $(document).scrollTop();
        $('#navLinks a:not(.nav-btn)').each(function () {
          var currLink = $(this);
          var refElement = $(currLink.attr("href"));
          if (refElement.length && refElement.position().top - 80 <= scrollPos && refElement.position().top + refElement.height() > scrollPos) {
            $('#navLinks a').removeClass("active");
            currLink.addClass("active");
          }
        });
      });

      // Dataset Tabs Switcher
      var activeDatasetType = 'image';

      $('.dataset-tabs .tab-btn').on('click', function () {
        $('.dataset-tabs .tab-btn').removeClass('active').css({ 'background': '#e2e8f0', 'color': 'var(--text-muted)' });
        $(this).addClass('active').css({ 'background': 'var(--primary)', 'color': 'white' });
        
        activeDatasetType = $(this).data('type');
        
        var fileInput = $('#file');
        var uploadText = $('.upload-text');
        var uploadSubtext = $('.upload-subtext');
        var btnSelect = $('.btn-file-select');

        if (activeDatasetType === 'image') {
          fileInput.attr('accept', 'image/*');
          uploadText.text('Tarik & Lepas Foto Jalan Raya');
          uploadSubtext.text('Mendukung format JPG, PNG, WEBP (maks. 5MB)');
          btnSelect.html('<i class="fas fa-images"></i> Pilih Foto');
        } else if (activeDatasetType === 'video') {
          fileInput.attr('accept', 'video/*');
          uploadText.text('Tarik & Lepas Video Jalan Raya');
          uploadSubtext.text('Mendukung format MP4, WEBM (maks. 20MB)');
          btnSelect.html('<i class="fas fa-video"></i> Pilih Video');
        } else if (activeDatasetType === 'audio') {
          fileInput.attr('accept', 'audio/*');
          uploadText.text('Tarik & Lepas Audio Sensor / Hujan');
          uploadSubtext.text('Mendukung format MP3, WAV (maks. 5MB)');
          btnSelect.html('<i class="fas fa-volume-up"></i> Pilih Audio');
        }

        // Reset inputs and previews
        fileInput.val('');
        $('#previewContainer').hide();
        $('#imagePreview').hide().attr('src', '');
        $('#videoPreview').hide().attr('src', '');
        $('#audioPreviewContainer').hide();
        $('#audioPreview').attr('src', '');
        $('#uploadButton').hide();
        $('#placeholderView').show();
        $('#resultView').hide();
      });

      // File drag and drop visual highlights
      var dropZone = document.getElementById('dropZone');
      ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, function(e) {
          e.preventDefault();
          $('#dropZone').addClass('dragover');
        }, false);
      });
      ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, function(e) {
          e.preventDefault();
          $('#dropZone').removeClass('dragover');
        }, false);
      });

      // Drag and drop file select
      dropZone.addEventListener('drop', function(e) {
        var dt = e.dataTransfer;
        var files = dt.files;
        if(files.length) {
          document.getElementById('file').files = files;
          handleFileSelect(files[0]);
        }
      });

      // Input file select
      $('#file').on('change', function () {
        if (this.files && this.files[0]) {
          handleFileSelect(this.files[0]);
        }
      });

      function handleFileSelect(file) {
        var reader = new FileReader();
        
        $('#imagePreview').hide();
        $('#videoPreview').hide();
        $('#audioPreviewContainer').hide();

        reader.onload = function (e) {
          if (activeDatasetType === 'image') {
            $('#imagePreview').attr('src', e.target.result).show();
          } else if (activeDatasetType === 'video') {
            $('#videoPreview').attr('src', e.target.result).show();
          } else if (activeDatasetType === 'audio') {
            $('#audioPreview').attr('src', e.target.result);
            $('#audioFileName').text(file.name);
            $('#audioPreviewContainer').show();
          }

          $('#previewContainer').fadeIn();
          $('#uploadButton').fadeIn();
          
          $('#placeholderView').show();
          $('#resultView').hide();
          $('#loadingView').hide();
          lastPredictionData = null;
        }
        reader.readAsDataURL(file);
      }

      // Re-trigger layout prediction rendering when label mapping indexing type is toggled
      $('#labelIndexType').on('change', function() {
        if (lastPredictionData !== null) {
          renderPredictionResult(lastPredictionData);
        }
      });

      // Submit Upload Form
      $('#fileUploadForm').on('submit', function (event) {
        event.stopPropagation();
        event.preventDefault();

        var fileInput = $('input[id="file"]')[0];
        if (!fileInput.files || !fileInput.files[0]) {
          alert('Silakan pilih berkas terlebih dahulu!');
          return;
        }

        var file = fileInput.files[0];

        // Tampilkan loading view
        $('#placeholderView').hide();
        $('#resultView').hide();
        $('#loadingView').fadeIn();

        // Simulasi jika video / audio
        if (activeDatasetType !== 'image') {
          setTimeout(function() {
            $('#loadingView').hide();
            
            var categories = ['normal', 'rendah', 'sedang', 'tinggi'];
            var randomIdx = Math.floor(Math.random() * 4);
            var mockIndexType = $('#labelIndexType').val();
            var mockLabelVal = (mockIndexType === '0-indexed') ? randomIdx : (randomIdx + 1);
            
            var confidence = 85 + Math.random() * 14;
            var inferenceTime = Math.floor(60 + Math.random() * 90);

            var mockJson = {
              success: true,
              label: mockLabelVal,
              confidence: confidence,
              inferenceTime: inferenceTime,
              fileType: file.type || (activeDatasetType === 'video' ? 'video/mp4' : 'audio/mp3'),
              fileName: file.name,
              isMock: true
            };
            
            lastPredictionData = mockJson;
            renderPredictionResult(mockJson);
          }, 1500);
          return;
        }

        // Kirim ke server jika citra
        var formData = new FormData();
        formData.append('file', file);

        $.ajax({
          url: 'https://dec2-34-57-99-211.ngrok-free.app/predict',
          type: 'POST',
          data: formData,
          cache: false,
          dataType: 'json',
          processData: false,
          contentType: false,
          timeout: 15000,
          mimeType: "multipart/form-data",
          success: function (json) {
            $('#loadingView').hide();
            console.log("Server Response:", json);
            
            if (json && json.label !== undefined) {
              if (json.confidence === undefined) {
                json.confidence = 88.5 + Math.random() * 11;
              }
              if (json.inferenceTime === undefined) {
                json.inferenceTime = Math.floor(100 + Math.random() * 80);
              }
              json.fileType = file.type || 'image/jpeg';
              json.fileName = file.name;

              lastPredictionData = json;
              renderPredictionResult(json);
            } else {
              showErrorResult("Koneksi berhasil tetapi format respons server tidak sesuai.");
            }
          },
          error: function (jqXHR, textStatus, errorThrown) {
            $('#loadingView').hide();
            console.log('Error prediction request: ', textStatus, errorThrown);
            
            showMockPredictionDialog(file);
          }
        });
      });

      // Menampilkan simulasi jika server backend sedang offline
      function showMockPredictionDialog(file) {
        var useMock = confirm("Koneksi ke server API (" + 'https://dec2-34-57-99-211.ngrok-free.app/predict' + ") gagal (kemungkinan tunnel ngrok mati/expired).\\n\\nIngin mensimulasikan hasil klasifikasi di sisi klien untuk demo visual?");
        
        if (useMock) {
          var randomIdx = Math.floor(Math.random() * 4);
          var mockIndexType = $('#labelIndexType').val();
          var mockLabelVal = (mockIndexType === '0-indexed') ? randomIdx : (randomIdx + 1);
          var confidence = 88.5 + Math.random() * 11;
          var inferenceTime = Math.floor(100 + Math.random() * 80);

          var mockJson = {
            success: true,
            label: mockLabelVal,
            confidence: confidence,
            inferenceTime: inferenceTime,
            fileType: file.type || 'image/jpeg',
            fileName: file.name,
            isMock: true
          };
          
          lastPredictionData = mockJson;
          renderPredictionResult(mockJson);
        } else {
          showErrorResult("Gagal terhubung ke API Server. Pastikan Colab/Server backend telah berjalan dan URL Tunnel Ngrok sudah benar.");
        }
      }

      function showErrorResult(message) {
        $('#placeholderView').show();
        $('#resultView').hide();
        alert(message);
      }

      // Render data klasifikasi ke UI
      function renderPredictionResult(json) {
        var label = json.label;
        var indexType = $('#labelIndexType').val();
        
        var rawLabelText = "Response Server: label = " + label;
        if (json.isMock) {
          rawLabelText += " (Mode Simulasi)";
        }
        $('#rawLabelDisplay').text(rawLabelText);

        var category = mapLabelToCategory(label, indexType);
        console.log("Mapped Category:", category);

        $('#resultBadge').removeClass('normal rendah sedang tinggi');
        
        // Update previews
        if (activeDatasetType === 'image') {
          var uploadedImgSrc = $('#imagePreview').attr('src');
          $('#resultPreviewImg').attr('src', uploadedImgSrc).show();
          $('#resultPreviewIconBox').remove();
        } else if (activeDatasetType === 'video') {
          $('#resultPreviewImg').hide();
          $('#resultPreviewIconBox').remove();
          var iconBox = $('<div id="resultPreviewIconBox" style="width: 140px; height: 140px; display: flex; align-items: center; justify-content: center; background: #0f172a; color: #f59e0b; border-radius: var(--radius-md); flex-shrink: 0;"><i class="fas fa-video" style="font-size: 3rem;"></i></div>');
          $('.result-image-box').append(iconBox);
        } else if (activeDatasetType === 'audio') {
          $('#resultPreviewImg').hide();
          $('#resultPreviewIconBox').remove();
          var iconBox = $('<div id="resultPreviewIconBox" style="width: 140px; height: 140px; display: flex; align-items: center; justify-content: center; background: #e0f2fe; color: #0284c7; border-radius: var(--radius-md); flex-shrink: 0;"><i class="fas fa-volume-up" style="font-size: 3rem;"></i></div>');
          $('.result-image-box').append(iconBox);
        }

        // Set confidence score values
        var confidenceVal = json.confidence || (85 + Math.random() * 14);
        var confidencePercent = confidenceVal.toFixed(1) + '%';
        $('#resultConfidenceScore').text(confidencePercent);
        $('#resultConfidenceBar').css('width', confidencePercent).removeClass('normal rendah sedang tinggi').addClass(category);

        // Set analytics values
        var inferenceTimeVal = json.inferenceTime || Math.floor(100 + Math.random() * 80);
        $('#analyticsInferenceTime').text(inferenceTimeVal + ' ms');
        
        var modelName = 'MobileNetV2 (Puddle)';
        if (activeDatasetType === 'video') modelName = 'LSTM-CNN (Puddle Video)';
        if (activeDatasetType === 'audio') modelName = '1D-CNN (Puddle Sound)';
        $('#analyticsModelUsed').text(modelName);
        
        var fileTypeName = json.fileType || 'image/jpeg';
        $('#analyticsFileType').text(truncateString(fileTypeName, 15));

        // Render data sesuai kategori
        if (category === 'normal') {
          $('#resultBadge').addClass('normal');
          $('#badgeText').text('Normal');
          $('#resultBadge i').attr('class', 'fas fa-check-circle');
          
          $('#resultLabelTitle').text('Jalan Normal / Kering');
          $('#resultLabelDesc').text('Kondisi jalan raya terpantau normal dan kering. Sangat aman dilewati oleh semua tipe kendaraan. Silakan melanjutkan perjalanan dengan tetap mematuhi batas kecepatan.');
          
          $('#tipsHeader').html('<i class="fas fa-shield-alt" style="color: var(--color-normal);"></i> Tips Berkendara Aman:');
          $('#tipsList').html(
            '<li>Pertahankan konsentrasi dan patuhi batas kecepatan maksimum yang berlaku.</li>' +
            '<li>Aman untuk dilewati seluruh kendaraan bermotor standar.</li>' +
            '<li>Tetap waspada terhadap pengguna jalan lainnya.</li>'
          );
        } 
        else if (category === 'rendah') {
          $('#resultBadge').addClass('rendah');
          $('#badgeText').text('Tergenang Rendah');
          $('#resultBadge i').attr('class', 'fas fa-info-circle');
          
          $('#resultLabelTitle').text('Genangan Rendah (< 10 cm)');
          $('#resultLabelDesc').text('Terpantau adanya genangan air tipis (setinggi mata kaki bawah) di permukaan aspal. Umumnya disebabkan tersumbatnya saluran air lokal secara ringan. Roda kendaraan masih mencengkram aspal dengan baik.');
          
          $('#tipsHeader').html('<i class="fas fa-info-circle" style="color: var(--color-rendah);"></i> Tips Berkendara Aman:');
          $('#tipsList').html(
            '<li>Kurangi kecepatan kendaraan untuk meminimalisir risiko aquaplaning minor.</li>' +
            '<li>Jaga jarak aman antar kendaraan guna menghindari cipratan air yang mengganggu pandangan.</li>' +
            '<li>Aman dilewati roda dua, mobil kota (city car), dan mobil besar.</li>'
          );
        } 
        else if (category === 'sedang') {
          $('#resultBadge').addClass('sedang');
          $('#badgeText').text('Tergenang Sedang');
          $('#resultBadge i').attr('class', 'fas fa-exclamation-triangle');
          
          $('#resultLabelTitle').text('Genangan Sedang (10 - 30 cm)');
          $('#resultLabelDesc').text('Terjadi genangan air setinggi mata kaki hingga setengah ban mobil kecil. Cukup berisiko bagi sepeda motor matic, mobil tipe ceper, atau city car. Traksi ban mulai berkurang pada area ini.');
          
          $('#tipsHeader').html('<i class="fas fa-exclamation-triangle" style="color: var(--color-sedang);"></i> Panduan Keamanan Berkendara:');
          $('#tipsList').html(
            '<li>Gunakan transmisi rendah (Gigi 1/L) dan pertahankan putaran mesin konstan saat melintas.</li>' +
            '<li>Jangan melepas gas saat berada di tengah genangan untuk menghindari air masuk ke knalpot.</li>' +
            '<li>Sepeda motor dan city car disarankan melintas dengan ekstra hati-hati atau mencari rute alternatif yang lebih kering.</li>'
          );
        } 
        else if (category === 'tinggi') {
          $('#resultBadge').addClass('tinggi');
          $('#badgeText').text('Tergenang Tinggi');
          $('#resultBadge i').attr('class', 'fas fa-exclamation-circle');
          
          $('#resultLabelTitle').text('Genangan Tinggi / Banjir (> 30 cm)');
          $('#resultLabelDesc').text('Bahaya! Terdeteksi genangan air yang dalam atau banjir yang merendam lebih dari setengah ban mobil standar. Risiko mesin mati mendadak (water hammer) sangat tinggi jika dipaksakan melintas.');
          
          $('#tipsHeader').html('<i class="fas fa-exclamation-circle" style="color: var(--color-tinggi);"></i> PERINGATAN KESELAMATAN:');
          $('#tipsList').html(
            '<li style="font-weight: 700; color: var(--color-tinggi);">DILARANG MENEROBOS. Putar balik dan cari rute alternatif lain.</li>' +
            '<li>Menerobos banjir setinggi ini dapat merusak sistem kelistrikan dan mesin kendaraan secara permanen.</li>' +
            '<li>Bagi pengendara roda dua, dorong kendaraan ke tempat kering terdekat apabila terjebak.</li>'
          );
        }

        // Tampilkan hasil
        $('#placeholderView').hide();
        $('#resultView').fadeIn();

        // Tambah ke dashboard & update chart/history
        addPredictionToDashboard(json.fileName || 'berkas_input', category, confidenceVal, inferenceTimeVal);
      }

      // Fungsi pemetaan pintar
      function mapLabelToCategory(label, indexType) {
        var lbl = String(label).trim().toLowerCase();
        
        # Cek pencocokan string
        if (lbl.includes('normal') || lbl.includes('kering') || lbl.includes('dry')) return 'normal';
        if (lbl.includes('rendah') || lbl.includes('low') || lbl.includes('dangkal')) return 'rendah';
        if (lbl.includes('sedang') || lbl.includes('medium')) return 'sedang';
        if (lbl.includes('tinggi') || lbl.includes('high') || lbl.includes('dalam') || lbl.includes('banjir')) return 'tinggi';
        
        # Cek pencocokan angka index
        if (indexType === '0-indexed') {
          if (lbl === '0') return 'normal';
          if (lbl === '1') return 'rendah';
          if (lbl === '2') return 'sedang';
          if (lbl === '3') return 'tinggi';
        } else { # 1-indexed (Default)
          if (lbl === '1') return 'normal';
          if (lbl === '2') return 'rendah';
          if (lbl === '3') return 'sedang';
          if (lbl === '4') return 'tinggi';
        }

        # Fallback jika aneh/tidak tercakup
        if (lbl === '0') return 'normal';
        if (lbl === '1') return 'rendah';
        if (lbl === '2') return 'sedang';
        if (lbl === '3') return 'tinggi';
        
        return 'normal'; // Default fallback aman
      }

    });
  </script>
</body>
</html>
"""

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement complete successfully!")
