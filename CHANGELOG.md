# Changelog

All the changes I made to this project (that I remembered to write down).

## [1.0.0] - 2024 (Hackathon Weekend)

### What Works
- ✅ Basic scam detection using NLP + behavior rules
- ✅ Streamlit dashboard with single and bulk analysis
- ✅ Risk scoring (0-100%)
- ✅ Explainable results with highlighted keywords
- ✅ Synthetic data generation
- ✅ Model training pipeline

### Known Issues
- Model is pretty simple (just Logistic Regression)
- English only
- Might flag some legitimate urgent messages as scams
- UI could be prettier
- No real-time API yet

### What I Learned
- TF-IDF is surprisingly effective for this
- Combining ML with rules works better than either alone
- Explainability is HARD but super important
- Streamlit is awesome for quick dashboards

## Future Plans

### v1.1 (Maybe)
- [ ] Add more languages
- [ ] Improve UI
- [ ] Add more test cases
- [ ] Better error messages

### v2.0 (If I Have Time)
- [ ] Try BERT or other transformers
- [ ] Add image analysis
- [ ] Build a proper API
- [ ] Add user feedback loop

### v3.0 (Pipe Dream)
- [ ] Real-time detection
- [ ] Mobile app
- [ ] Multi-modal analysis (text + images + behavior)
- [ ] Federated learning for privacy

---

*This is a living document - I'll update it when I remember to*
