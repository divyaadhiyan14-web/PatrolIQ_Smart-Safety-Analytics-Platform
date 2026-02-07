# PatrolIQ - Deployment Guide

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended for Production)

**Advantages:**
- Easy deployment from GitHub
- Automatic updates on push
- Free tier available
- SSL included

**Steps:**

1. **Push to GitHub**
   ```bash
   git push origin main
   ```

2. **Connect to Streamlit Cloud**
   - Visit: https://share.streamlit.io/
   - Click "New app"
   - Select your repository

3. **Configure app**
   - Repository: `PatrolIQ_Smart-Safety-Analytics-Platform`
   - Branch: `main`
   - Main file path: `streamlit_app/app.py`

4. **Set environment variables** (if needed)
   - Add in Streamlit Cloud dashboard
   - Secrets management available

### Option 2: Docker Deployment

**Advantages:**
- Self-hosted
- Full control over infrastructure
- Works anywhere Docker runs

**Steps:**

1. **Build image**
   ```bash
   docker build -f docker/Dockerfile -t patroliq:latest .
   ```

2. **Run container**
   ```bash
   docker run -p 8501:8501 patroliq:latest
   ```

3. **Using docker-compose**
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```

### Option 3: Heroku Deployment

**Procfile** (create in root):
```
web: streamlit run streamlit_app/app.py --server.port=$PORT --server.address=0.0.0.0
```

**Deploy:**
```bash
heroku create patroliq-app
git push heroku main
```

### Option 4: AWS Deployment

**EC2 Instance:**
1. Launch t2.medium instance
2. Install Docker
3. Deploy using docker-compose
4. Configure security groups
5. Set up Route 53 DNS

**ECS (Elastic Container Service):**
1. Create ECR repository
2. Push Docker image
3. Create ECS task definition
4. Configure load balancer

### Option 5: Google Cloud Run

**Deploy:**
```bash
gcloud run deploy patroliq \
  --source . \
  --platform managed \
  --region us-central1 \
  --port 8501
```

## 📋 Pre-Deployment Checklist

- [ ] All code committed and pushed
- [ ] Environment variables documented
- [ ] Requirements.txt up-to-date
- [ ] Docker image builds successfully
- [ ] All tests pass
- [ ] Performance tested with 500K records
- [ ] Logging configured
- [ ] Error handling verified
- [ ] Data source configured
- [ ] MLflow tracking tested

## 🔐 Security Considerations

### Environment Variables
```bash
# Store sensitive data in environment variables
export MLFLOW_TRACKING_URI=https://mlflow.example.com
export API_SECRET_KEY=your-secret-key
export DATABASE_URL=postgres://...
```

### Data Security
- Use encrypted connections to data sources
- Mask sensitive information in logs
- Validate all user inputs
- Implement rate limiting

### Model Security
- Version all models in MLflow
- Audit model changes
- Use model signatures for validation
- Keep models updated

## 📊 Monitoring & Maintenance

### Health Checks
```bash
# Check application health
curl http://localhost:8501/_stcore/health

# Monitor container health
docker ps --all
```

### Logging
```bash
# View application logs
docker logs patroliq-analytics

# Enable verbose logging
STREAMLIT_LOGGER_LEVEL=debug streamlit run app.py
```

### Metrics
- Monitor CPU/Memory usage
- Track request latencies
- Monitor model performance
- Check data update frequency

## 🔄 Continuous Deployment

### GitHub Actions Workflow

**.github/workflows/deploy.yml**:
```yaml
name: Deploy PatrolIQ

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build Docker image
        run: docker build -t patroliq:${{ github.sha }} .
      
      - name: Push to registry
        run: docker push registry.example.com/patroliq:${{ github.sha }}
      
      - name: Deploy to production
        run: |
          ssh deploy@example.com "docker pull registry.example.com/patroliq:${{ github.sha }}"
          ssh deploy@example.com "docker-compose -f docker-compose.yml up -d"
```

## 🛠️ Troubleshooting

### Issue: High Memory Usage
**Solution:**
- Reduce sample size
- Use streaming data processing
- Configure memory limits in config

### Issue: Slow Performance
**Solution:**
- Enable caching
- Optimize feature calculations
- Use vectorized operations
- Profile with `cProfile`

### Issue: Model Loading Errors
**Solution:**
- Verify model format compatibility
- Check MLflow artifact paths
- Validate model signatures

## 📈 Scaling Considerations

### Horizontal Scaling
- Use load balancer (Nginx, HAProxy)
- Deploy multiple application instances
- Configure session persistence

### Vertical Scaling
- Increase container resources
- Use faster CPU instances
- Increase memory allocation

### Data Scaling
- Implement data pagination
- Use efficient data formats
- Cache frequently accessed data

## 📞 Production Support

- Set up monitoring alerts
- Document runbooks for common issues
- Implement incident response procedures
- Regular backup and disaster recovery tests

## 🔄 Update & Rollback

### Update Process
```bash
# Pull latest code
git pull origin main

# Rebuild docker image
docker build -f docker/Dockerfile -t patroliq:latest .

# Stop old containers
docker-compose down

# Start new containers
docker-compose up -d
```

### Rollback Process
```bash
# Switch to previous version
git checkout <previous-commit>

# Rebuild and deploy
docker-compose up -d
```

---

**Ready to deploy PatrolIQ!** 🚀
