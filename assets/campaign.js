/* Shared behaviour for pixorik.com pages: WhatsApp buttons, sticky mobile CTA and the Web3Forms enquiry form. */
(function(){
  // WhatsApp buttons: <a data-wa data-wa-text="..." hidden>. Shown only when a number is set in site-config.js
  var wa=(window.PIXORIK&&window.PIXORIK.whatsapp||'').replace(/\D/g,'');
  document.querySelectorAll('[data-wa]').forEach(function(a){
    if(!wa){a.hidden=true;return}
    a.href='https://wa.me/'+wa+'?text='+encodeURIComponent(a.getAttribute('data-wa-text')||'Hi Pixorik, I would like to know more.');
    a.target='_blank';a.rel='noopener';a.hidden=false;
  });

  // prices by country: India -> INR, UK -> GBP, everyone else -> USD (see site-config.js)
  var P=window.PIXORIK&&window.PIXORIK.prices;
  if(P){
    var guess=function(){
      var q=(new URLSearchParams(location.search).get('currency')||'').toUpperCase();
      if(P[q])return q;
      try{var s=localStorage.getItem('pixorik-currency');if(P[s])return s}catch(e){}
      var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
      if(/^Asia\/(Kolkata|Calcutta)$/.test(tz))return 'INR';
      if(/^Europe\/(London|Belfast|Guernsey|Jersey|Isle_of_Man)$/.test(tz))return 'GBP';
      return 'USD';
    };
    var setCur=function(c,save){
      var p=P[c];if(!p)return;
      document.querySelectorAll('[data-price]').forEach(function(el){var v=p[el.getAttribute('data-price')];if(v)el.textContent=v});
      document.querySelectorAll('[data-cur]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-cur')===c)});
      document.querySelectorAll('select[data-budget]').forEach(function(sel){
        var keep=sel.options[0].outerHTML;
        sel.innerHTML=keep+p.budget.map(function(o){return '<option>'+o+'</option>'}).join('')+'<option>Not sure yet</option>';
      });
      document.querySelectorAll('input[name=currency]').forEach(function(i){i.value=c});
      document.querySelectorAll('[data-cur-only]').forEach(function(el){el.hidden=el.getAttribute('data-cur-only')!==c});
      document.documentElement.setAttribute('data-currency',c);
      if(save){try{localStorage.setItem('pixorik-currency',c)}catch(e){}}
    };
    document.querySelectorAll('[data-cur]').forEach(function(b){b.addEventListener('click',function(){setCur(b.getAttribute('data-cur'),true)})});
    setCur(guess(),false);
  }

  // "Choose <plan>" buttons note the plan in the form
  document.querySelectorAll('[data-plan]').forEach(function(b){b.addEventListener('click',function(){var i=document.querySelector('input[name=plan]');if(i)i.value=b.getAttribute('data-plan')})});

  // sticky CTA on mobile: show after the hero, hide near the form
  var mCta=document.getElementById('mCta'),contactEl=document.getElementById('contact');
  if(mCta&&contactEl){
    var upd=function(){var r=contactEl.getBoundingClientRect();mCta.classList.toggle('show',scrollY>500&&r.top>innerHeight*0.6)};
    addEventListener('scroll',upd,{passive:true});upd();
  }

  // enquiry form (Web3Forms)
  var form=document.getElementById('projectForm');
  if(!form||form.dataset.wired)return;
  form.dataset.wired='1';
  var status=document.getElementById('formStatus'),sendBtn=form.querySelector('button[type=submit]'),label=sendBtn.textContent;
  var show=function(cls,msg){status.className='status show '+cls;status.textContent=msg};
  form.addEventListener('submit',async function(e){
    e.preventDefault();
    if(!form.checkValidity()){
      var bad=form.querySelector(':invalid');bad.focus();
      show('err',bad.type==='email'?'Enter a valid email address so we can reply.':'Fill in the required fields so we can understand your business.');return;
    }
    sendBtn.disabled=true;sendBtn.textContent='Sending…';show('wait','Sending your details…');
    try{
      var res=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(form)))});
      var d=await res.json();
      if(d.success){form.reset();form.classList.add('sent');status.className='status'}
      else show('err','Your message didn’t go through. Email us at contact@pixorik.com.');
    }catch(err){show('err','No connection. Check your internet and try again, or email contact@pixorik.com.')}
    sendBtn.disabled=false;sendBtn.textContent=label;
  });
})();
