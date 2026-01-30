# Kubernetes Manifests (yaml files) for Student Management System
# This directory contains all Kubernetes configuration files

## Files Overview:

1. **postgres-pvc.yaml** - PersistentVolumeClaim for PostgreSQL data storage
2. **postgres-deployment.yaml** - PostgreSQL database deployment
3. **postgres-service.yaml** - Service to expose PostgreSQL
4. **backend-deployment.yaml** - FastAPI backend deployment
5. **backend-service.yaml** - Service to expose backend API
6. **frontend-deployment.yaml** - Streamlit frontend deployment
7. **frontend-service.yaml** - Service to expose frontend UI
8. **configmap.yaml** - Configuration data (non-sensitive)
9. **secret.yaml** - Sensitive data (credentials)

## Quick Start

### Apply all manifests:
```bash
kubectl apply -f k8s/
```

### Check status:pvc
```bash
kubectl get pods
kubectl get services
kubectl get pvc
```

### Access the application:
```bash
# Frontend (Streamlit UI)
kubectl port-forward service/frontend-service 8501:8501

# Backend API
kubectl port-forward service/backend-service 8000:8000
```

### View logs:
```bash
kubectl logs -f deployment/postgres
kubectl logs -f deployment/backend
kubectl logs -f deployment/frontend
```

### Delete all resources:
```bash
kubectl delete -f k8s/
```

## Architecture

```
User → frontend-service (NodePort/LoadBalancer)
         ↓
       Frontend Pod (Streamlit)
         ↓
       backend-service (ClusterIP)
         ↓
       Backend Pod (FastAPI)
         ↓
       postgres-service (ClusterIP)
         ↓
       PostgreSQL Pod
         ↓
       PersistentVolume
```
