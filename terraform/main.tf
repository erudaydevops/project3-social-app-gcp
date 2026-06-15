terraform {
  required_providers {
    google = { source = "hashicorp/google", version = "~> 4.0" }
  }
}
provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_container_cluster" "primary" {
  name     = "social-app-cluster-${var.env}"
  location = var.region
  remove_default_node_pool = true
  initial_node_count       = 1
}

resource "google_container_node_pool" "primary_nodes" {
  name       = "social-app-node-pool"
  location   = var.region
  cluster    = google_container_cluster.primary.name
  node_count = 2

  node_config {
    machine_type = "e2-medium"
    oauth_scopes = ["https://www.googleapis.com/auth/cloud-platform"]
  }
}

resource "google_artifact_registry_repository" "my_repo" {
  location      = var.region
  repository_id = "social-app-repo"
  description   = "Docker repository"
  format        = "DOCKER"
}
