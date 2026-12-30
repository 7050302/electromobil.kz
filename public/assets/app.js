(function () {
  'use strict';

  // Pure calculation helpers (also exported for Node unit tests)
  function computeTco(params) {
    var kmYear = Number(params.kmYear) || 20000;
    var kwhPrice = Number(params.kwhPrice) || 28;
    var evCons = Number(params.evCons) || 20;
    var gasCons = Number(params.gasCons) || 11;
    var gasPrice = Number(params.gasPrice) || 265;

    var evEnergyYear = (kmYear / 100) * evCons * kwhPrice;
    var evServiceYear = (kmYear / 20000) * 25000; // cabin filter / brake inspection
    var evTotalYear = Math.round(evEnergyYear + evServiceYear);

    var gasFuelYear = (kmYear / 100) * gasCons * gasPrice;
    var gasServiceYear = (kmYear / 10000) * 45000; // oil & filters every 10k km
    var gasTaxYear = 35000; // average KZ transport tax
    var gasTotalYear = Math.round(gasFuelYear + gasServiceYear + gasTaxYear);

    var saveYear = gasTotalYear - evTotalYear;
    return {
      evYear: evTotalYear,
      gasYear: gasTotalYear,
      saveYear: saveYear,
      save5y: saveYear * 5,
      evPerKm: Math.round((evTotalYear / kmYear) * 10) / 10,
      gasPerKm: Math.round((gasTotalYear / kmYear) * 10) / 10
    };
  }

  function computeCharge(params) {
    var batteryKwh = Number(params.batteryKwh) || 80;
    var powerKw = Number(params.powerKw) || 7;
    var fraction = Number(params.fraction) || 0.6;
    var tariff = Number(params.tariff) || 28;

    // Account for ~10% AC/DC conversion losses and realistic DC taper above 80%
    var netKwh = batteryKwh * fraction;
    var billedKwh = netKwh * 1.1;
    var effPower = powerKw >= 60 ? powerKw * (fraction > 0.7 ? 0.62 : 0.78) : powerKw * 0.92;
    var minutes = Math.max(8, Math.round((netKwh / effPower) * 60));
    var costKzt = Math.round(billedKwh * tariff);
    return {
      billedKwh: Math.round(billedKwh * 10) / 10,
      minutes: minutes,
      costKzt: costKzt
    };
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { computeTco: computeTco, computeCharge: computeCharge };
    return;
  }

  function fmtKzt(n) {
    return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' ₸';
  }

  function fmtTime(mins, isKk) {
    var h = Math.floor(mins / 60);
    var m = mins % 60;
    if (h === 0) return m + (isKk ? ' мин' : ' мин');
    return h + (isKk ? ' сағ ' : ' ч ') + m + (isKk ? ' мин' : ' мин');
  }

  // Mobile nav toggle
  var burger = document.getElementById('evBurger');
  var nav = document.getElementById('evNav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Catalog client-side filtering & sorting
  var grid = document.getElementById('evCatalogGrid');
  if (grid) {
    var fBrand = document.getElementById('fBrand');
    var fPt = document.getElementById('fPowertrain');
    var fDrive = document.getElementById('fDrive');
    var fPort = document.getElementById('fPort');
    var fMaxPrice = document.getElementById('fMaxPrice');
    var fSort = document.getElementById('fSort');
    var countEl = document.getElementById('evCount');
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.ev-card'));

    function applyCatalogFilters() {
      var brand = fBrand ? fBrand.value : '';
      var pt = fPt ? fPt.value : '';
      var drive = fDrive ? fDrive.value : '';
      var port = fPort ? fPort.value : '';
      var maxPrice = fMaxPrice && fMaxPrice.value ? Number(fMaxPrice.value) : 0;
      var sort = fSort ? fSort.value : 'default';

      var visible = [];
      cards.forEach(function (card) {
        var ok = true;
        if (brand && card.dataset.brand !== brand) ok = false;
        if (pt && card.dataset.powertrain !== pt) ok = false;
        if (drive && card.dataset.drive !== drive) ok = false;
        if (port && card.dataset.port !== port) ok = false;
        if (maxPrice && Number(card.dataset.price) > maxPrice) ok = false;
        card.style.display = ok ? '' : 'none';
        if (ok) visible.push(card);
      });

      if (sort !== 'default') {
        visible.sort(function (a, b) {
          if (sort === 'price_asc') return Number(a.dataset.price) - Number(b.dataset.price);
          if (sort === 'price_desc') return Number(b.dataset.price) - Number(a.dataset.price);
          if (sort === 'winter_desc') return Number(b.dataset.winter) - Number(a.dataset.winter);
          return 0;
        });
        visible.forEach(function (card) { grid.appendChild(card); });
      }
      if (countEl) countEl.textContent = String(visible.length);
    }

    [fBrand, fPt, fDrive, fPort, fMaxPrice, fSort].forEach(function (el) {
      if (el) el.addEventListener('change', applyCatalogFilters);
    });
  }

  // TCO Calculator (EV vs Gas KZ)
  var tcoRoot = document.getElementById('evTcoCalc');
  if (tcoRoot) {
    var isKk = tcoRoot.dataset.lang === 'kk';
    var elCity = document.getElementById('calcCity');
    var elMode = document.getElementById('calcChargeMode');
    var elKm = document.getElementById('calcKmYear');
    var elEv = document.getElementById('calcEvCons');
    var elGas = document.getElementById('calcGasCons');
    var elGasP = document.getElementById('calcGasPrice');

    function updateTco() {
      var opt = elCity.options[elCity.selectedIndex];
      var day = Number(opt.dataset.day) || 28;
      var night = Number(opt.dataset.night) || 16;
      var mode = elMode.value;
      var kwhPrice = mode === 'night' ? night : (mode === 'day' ? day : (mode === 'mixed' ? (day + 105) / 2 : 105));

      document.getElementById('calcKmYearVal').textContent = Number(elKm.value).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
      document.getElementById('calcEvConsVal').textContent = elEv.value;
      document.getElementById('calcGasConsVal').textContent = elGas.value;
      document.getElementById('calcGasPriceVal').textContent = elGasP.value;

      var r = computeTco({
        kmYear: elKm.value,
        kwhPrice: kwhPrice,
        evCons: elEv.value,
        gasCons: elGas.value,
        gasPrice: elGasP.value
      });

      document.getElementById('resSave5y').textContent = fmtKzt(r.save5y);
      document.getElementById('resSave1y').textContent = (isKk ? 'Жылына үнем: ' : 'Экономия в год: ') + fmtKzt(r.saveYear);
      document.getElementById('resEvYear').textContent = fmtKzt(r.evYear);
      document.getElementById('resGasYear').textContent = fmtKzt(r.gasYear);
      document.getElementById('resEvKm').textContent = r.evPerKm + (isKk ? ' ₸ / км' : ' ₸ / км');
      document.getElementById('resGasKm').textContent = r.gasPerKm + (isKk ? ' ₸ / км' : ' ₸ / км');
    }

    [elCity, elMode, elKm, elEv, elGas, elGasP].forEach(function (el) {
      if (el) {
        el.addEventListener('input', updateTco);
        el.addEventListener('change', updateTco);
      }
    });
    updateTco();
  }

  // Charging Calculator
  var chgRoot = document.getElementById('evChargeCalc');
  if (chgRoot) {
    var isKk2 = document.documentElement.lang === 'kk';
    var elModel = document.getElementById('chgModel');
    var elBat = document.getElementById('chgBattery');
    var elPow = document.getElementById('chgPower');
    var elRng = document.getElementById('chgRange');

    if (elModel && elModel.value) {
      var sel = elModel.options[elModel.selectedIndex];
      if (sel && sel.dataset.kwh) elBat.value = Math.round(Number(sel.dataset.kwh));
    }

    function updateChg() {
      var opt = elPow.options[elPow.selectedIndex];
      document.getElementById('chgBatteryVal').textContent = elBat.value;
      var r = computeCharge({
        batteryKwh: elBat.value,
        powerKw: elPow.value,
        fraction: elRng.value,
        tariff: opt ? opt.dataset.tariff : 28
      });
      document.getElementById('resChgTime').textContent = fmtTime(r.minutes, isKk2);
      document.getElementById('resChgKwh').textContent = r.billedKwh + (isKk2 ? ' кВт·сағ' : ' кВт·ч');
      document.getElementById('resChgCost').textContent = fmtKzt(r.costKzt);
    }

    if (elModel) {
      elModel.addEventListener('change', function () {
        var sel = elModel.options[elModel.selectedIndex];
        if (sel && sel.dataset.kwh) {
          elBat.value = Math.round(Number(sel.dataset.kwh));
        }
        updateChg();
      });
    }
    [elBat, elPow, elRng].forEach(function (el) {
      if (el) {
        el.addEventListener('input', updateChg);
        el.addEventListener('change', updateChg);
      }
    });
    updateChg();
  }

  // Interactive Charging Map (Leaflet + OpenStreetMap)
  var mapEl = document.getElementById('evChargingMap');
  var stationsScript = document.getElementById('evStationsData');
  if (mapEl && stationsScript && typeof window.L !== 'undefined') {
    var stations = [];
    try { stations = JSON.parse(stationsScript.textContent || '[]'); } catch (e) {}
    var isKkMap = mapEl.dataset.lang === 'kk';
    var initLat = Number(mapEl.dataset.lat) || 48.0196;
    var initLng = Number(mapEl.dataset.lng) || 66.9237;
    var initZoom = Number(mapEl.dataset.zoom) || 5;

    var map = window.L.map(mapEl, { scrollWheelZoom: false }).setView([initLat, initLng], initZoom);
    window.L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 18,
      attribution: '&copy; OpenStreetMap'
    }).addTo(map);

    var markersLayer = window.L.layerGroup().addTo(map);
    var markerById = {};
    var portSel = document.getElementById('mapFilterPort');
    var powSel = document.getElementById('mapFilterPower');
    var mapCountEl = document.getElementById('evMapCount');
    var listEl = document.getElementById('evStationList');
    var stationCards = listEl ? Array.prototype.slice.call(listEl.querySelectorAll('.ev-station-card')) : [];

    function escHtml(str) {
      return String(str || '').replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }

    function buildPopup(st) {
      var g2 = 'https://2gis.kz/geo/' + encodeURIComponent(st.lng + ',' + st.lat);
      var ym = 'https://yandex.kz/maps/?rtext=~' + encodeURIComponent(st.lat + ',' + st.lng) + '&rtt=auto';
      var powTxt = Number(st.power_kw) > 0 ? (' · <strong>' + st.power_kw + ' кВт</strong>') : '';
      var portsTxt = (st.ports && st.ports.length) ? (escHtml(st.ports.join(', ')) + ' · ') : '';
      var tariffTxt = Number(st.tariff_kzt) > 0 ? (' (~' + st.tariff_kzt + ' ₸)') : '';
      return '<div class="ev-popup">'
        + '<h4>' + escHtml(st.name) + '</h4>'
        + '<p>' + escHtml(st.address || st.network) + powTxt + '</p>'
        + '<p>' + portsTxt + escHtml(st.network) + tariffTxt + '</p>'
        + '<div class="ev-popup-links">'
        + '<a href="' + g2 + '" target="_blank" rel="noopener noreferrer">2GIS</a>'
        + '<a href="' + ym + '" target="_blank" rel="noopener noreferrer">' + (isKkMap ? 'Маршрут' : 'Яндекс.Карты') + '</a>'
        + '</div></div>';
    }

    function renderStations() {
      var needPort = portSel ? portSel.value : '';
      var minPow = powSel ? Number(powSel.value) : 0;
      markersLayer.clearLayers();
      markerById = {};
      var visibleIds = {};
      var count = 0;

      stations.forEach(function (st) {
        var ports = st.ports || [];
        if (needPort && ports.indexOf(needPort) === -1) return;
        if (minPow && Number(st.power_kw) < minPow) return;
        count++;
        visibleIds[st.id] = true;

        var pow = Number(st.power_kw) || 0;
        var cls = pow >= 120 ? 'ev-pin ev-pin-fast' : 'ev-pin';
        var label = pow > 0 ? ('⚡' + pow) : '⚡';
        var icon = window.L.divIcon({
          className: '',
          html: '<div class="' + cls + '">' + label + '</div>',
          iconSize: [pow > 0 ? 52 : 28, 24],
          iconAnchor: [pow > 0 ? 26 : 14, 12]
        });
        var mk = window.L.marker([st.lat, st.lng], { icon: icon }).bindPopup(buildPopup(st));
        mk.addTo(markersLayer);
        markerById[st.id] = mk;
      });

      stationCards.forEach(function (card) {
        card.style.display = visibleIds[card.dataset.id] ? '' : 'none';
      });
      if (mapCountEl) mapCountEl.textContent = String(count);
    }

    stationCards.forEach(function (card) {
      card.addEventListener('click', function (e) {
        if (e.target && e.target.tagName === 'A') return;
        var mk = markerById[card.dataset.id];
        var lat = Number(card.dataset.lat);
        var lng = Number(card.dataset.lng);
        if (lat && lng) {
          map.flyTo([lat, lng], 14, { duration: 0.5 });
          mapEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
          if (mk) setTimeout(function () { mk.openPopup(); }, 450);
        }
      });
    });

    if (portSel) portSel.addEventListener('change', renderStations);
    if (powSel) powSel.addEventListener('change', renderStations);
    renderStations();
  }
})();
