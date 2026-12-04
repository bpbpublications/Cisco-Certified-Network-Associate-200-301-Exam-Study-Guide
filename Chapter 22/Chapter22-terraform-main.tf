# Make the interface a routed port and bring it up
resource "nxos_physical_interface" "server1_l3" {
  interface_id = var.server1_intf     # ex eth1/1
  description  = "Configured by Terraform"
  admin_state  = "up"                 # no shutdown
  layer        = "Layer3"             # no switchport
}
