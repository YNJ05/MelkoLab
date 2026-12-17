terraform {
  required_providers {
    kind = {
      source  = "tehcyx/kind"
      version = ">= 0.6.0, < 1.0.0"
    }
  }
}

resource "kind_cluster" "melkolab" {
  name           = "melkolab"
  wait_for_ready = true
  kubeconfig_path = "${path.module}/kubeconfig"
}
