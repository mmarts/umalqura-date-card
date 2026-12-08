if (!customElements.get('umalqura-date-card')) {
  await new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.type = 'module';
    script.src = new URL('./umalqura-date-card.js?v=1.0.0', import.meta.url).href;
    script.onload = resolve;
    script.onerror = () => reject(new Error('UmmAlQura card could not load'));
    document.head.append(script);
  });
}
