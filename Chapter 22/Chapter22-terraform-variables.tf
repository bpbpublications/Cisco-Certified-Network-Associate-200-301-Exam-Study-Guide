variable "nxos_username" {}
variable "nxos_password" { sensitive = true }
variable "nxos_url" {}

# Your server facing port on the switch
variable "server1_intf" {
  description = "NX-OS interface ID such as eth1/1"
  default     = "eth1/1"
}
